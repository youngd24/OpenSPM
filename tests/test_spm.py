# SPDX-License-Identifier: GPL-3.0-or-later
"""Tests that need no phone system. Every byte here is made up."""
import contextlib
import io
import os
import signal
import tempfile
import unittest
from unittest import mock

import openspm
from spm import SpmError, console, files, inventory, reports
from spm.screen import KEYS, LOG_OFF, MENU, Screen


def row(number, text, clear=False):
    kind = b'A' if clear else b'a'
    return (b'\x1b' + kind + b'\x00' + bytes([0x10 + number])
            + b'\x00\x13\x24' + text + b'\x00')


class FakePort:
    """Hands out these chunks, raising any that is an exception."""

    def __init__(self, *chunks):
        self.chunks = list(chunks)
        self.sent = []

    def send(self, *data):
        self.sent.extend(data)

    def wait(self, seconds):
        return bool(self.chunks)

    def take(self):
        chunk = self.chunks.pop(0)
        if isinstance(chunk, BaseException):
            raise chunk
        return chunk


class ScreenTest(unittest.TestCase):
    def test_soft_keys_sit_beside_their_words(self):
        screen = Screen()
        screen.draw(row(0, b'Menu >', clear=True)
                    + row(2, b'First       Sixth')
                    + row(6, b'Exit        Tenth'))
        self.assertEqual(screen.title, 'Menu >')
        self.assertEqual(screen.find('First'), KEYS[1])
        self.assertEqual(screen.find('Sixth'), KEYS[6])
        self.assertEqual(screen.find('Exit'), KEYS[5])
        self.assertEqual(screen.find('Tenth'), KEYS[10])
        self.assertIsNone(screen.find('Missing'))

    def test_writing_the_first_row_clears_the_rest(self):
        screen = Screen()
        screen.draw(row(0, b'One') + row(3, b'left over'))
        screen.draw(row(0, b'Two'))
        self.assertEqual(screen.rows[3], '')

    def test_a_row_in_cells(self):
        screen = Screen()
        screen.draw(b'\x1bN\x00\x10\x00\x13\x24'
                    b'\x13\x21SysPro\x13\x21g/Main')
        self.assertEqual(screen.title, 'SysProg/Main')


class ArgumentsTest(unittest.TestCase):
    def test_a_mistake_shows_the_examples(self):
        for argv in ([], ['get-reports']):
            said = io.StringIO()
            with contextlib.redirect_stderr(said):
                with self.assertRaises(SystemExit):
                    openspm.arguments(argv)
            self.assertIn('get-reports "Dial Plan"', said.getvalue())


class SessionTest(unittest.TestCase):
    def test_a_failed_log_on_still_logs_off(self):
        port = FakePort()
        port.read = lambda **wanted: b'not a screen'
        port.close = lambda: port.sent.append('closed')
        with mock.patch.object(console, 'Port', return_value=port), \
                mock.patch.object(console, 'others_using', return_value=[]), \
                mock.patch.object(console.time, 'sleep'), \
                mock.patch.object(console.signal, 'signal'), \
                self.assertRaises(SpmError):
            with console.session('/dev/null'):
                self.fail('should not have logged on')
        self.assertEqual(port.sent[-4:], [MENU, LOG_OFF, 0x0d, 'closed'])


class InterruptTest(unittest.TestCase):
    def test_ctrl_c_logs_off_and_a_second_one_does_not_stop_it(self):
        port = FakePort()
        port.read = lambda **wanted: row(0, b'SPM Main Menu', clear=True)
        port.close = lambda: port.sent.append('closed')

        def send(*data):
            port.sent.extend(data)
            if data == (MENU,):          # impatient, during the log off
                os.kill(os.getpid(), signal.SIGINT)

        port.send = send
        before = signal.getsignal(signal.SIGINT)
        with mock.patch.object(console, 'Port', return_value=port), \
                mock.patch.object(console, 'others_using', return_value=[]), \
                mock.patch.object(console, 'say') as said, \
                mock.patch.object(console.time, 'sleep'), \
                self.assertRaises(KeyboardInterrupt):
            with console.session('/dev/null'):
                os.kill(os.getpid(), signal.SIGINT)
                self.fail('should have been interrupted')
        self.assertEqual(port.sent[-4:], [MENU, LOG_OFF, 0x0d, 'closed'])
        self.assertIn('Still logging off', said.call_args[0][0])
        self.assertEqual(signal.getsignal(signal.SIGINT), before)


def screen_of(title, *lines):
    data = row(0, title, clear=True)
    for number, text in enumerate(lines, 2):
        data += row(number, text)
    return data


class VersionTest(unittest.TestCase):
    def test_it_walks_by_word_to_the_processor_screen(self):
        port = FakePort()
        replies = [screen_of(b'Maintenance:', b'System', b'Slot', b'Port'),
                   screen_of(b'System:', b'Status      Upgrd/Instll',
                             b'Error Log   MW LP Update', b'Inventory'),
                   screen_of(b'System Inventory:      >', b'Board Processor',
                             b'Hardware Vintage: 00', b'LEGEND 9.9 V1.2')]
        port.read = lambda **wanted: replies.pop(0)
        legend = console.Console(port)
        legend.screen.draw(screen_of(b'SPM Main Menu',
                                     b'Sys Program  Maintenance'))
        self.assertEqual(inventory.version(legend), 'LEGEND 9.9 V1.2')
        self.assertEqual(port.sent, [KEYS[6], KEYS[1], KEYS[3]])

    def test_the_option_spelling_is_accepted(self):
        for argv in (['get-sysversion'], ['--get-sysversion', '--port', 'x']):
            self.assertIs(openspm.arguments(argv).run, openspm.get_sysversion)


class ReportTest(unittest.TestCase):
    def test_plain_text(self):
        body = b'\x00\x00\rATitle\n\x0c\x00\rAPage two\r\n'
        self.assertEqual(reports.plain(body), 'Title\n\x0cPage two\n')

    def test_receive_ends_at_the_mark_even_when_split(self):
        port = FakePort(b'hello ', b'world\x1bP', b'3')
        kept = []
        got = reports.receive(port, 'x', lambda c, first: kept.append(c))
        self.assertEqual(got, b'hello world\x1bP3')
        self.assertEqual(port.sent, [])

    def test_an_interrupt_keeps_what_came_and_presses_exit(self):
        port = FakePort(b'abc', KeyboardInterrupt(), b'still coming')
        kept = bytearray()
        with self.assertRaises(KeyboardInterrupt):
            reports.receive(port, 'x', lambda c, first: kept.extend(c))
        self.assertEqual(bytes(kept), b'abc')
        self.assertEqual(port.sent, [KEYS[5]])
        self.assertEqual(port.chunks, [])


class FilesTest(unittest.TestCase):
    def test_the_partial_file_goes_when_the_report_is_saved(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, files.safe_name('Dial Plan'))
            files.partial(path, b'ab', True)
            files.partial(path, b'cd', False)
            with open(path + '.partial', 'rb') as f:
                self.assertEqual(f.read(), b'abcd')
            files.finish(path + '.txt', b'abcd\n')
            self.assertEqual(os.listdir(folder), ['Dial-Plan.txt'])


if __name__ == '__main__':
    unittest.main()
