# SPDX-License-Identifier: GPL-3.0-or-later
"""Tests that need no phone system. Every byte here is made up."""
import os
import tempfile
import unittest
from unittest import mock

from spm import SpmError, console, files, reports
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
