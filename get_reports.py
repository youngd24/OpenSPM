#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Fetch a Merlin Legend's printed reports over its Admin port, without WinSPM.

  python3 get_reports.py --list              log in and list the report types
  python3 get_reports.py "Dial Plan" All     fetch these reports

  --port    serial port on the Admin cable (SPM_PORT; default /dev/ttyUSB0)
  --via     ssh to this Linux host, which has the cable (SPM_VIA)
  --system  a name for the phone system (SPM_SYSTEM; default "legend")
  --data    where reports are saved (SPM_DATA; default ~/merlin-reports)

The serial side needs Linux and only Python's standard library. With --via the
command can be run from any machine that has ssh: the script sends itself over.
See protocol.md for what goes over the line.

It presses only Sys Program, Exit, More, Print, the report's name and Menu,
each found by its word on the screen, and stops if the word is not there.
Nothing else may be using the port, and Print Opts must be set to PC Port.

A report is written to <name>.partial as it arrives, then saved as <name>.txt.
If the run is interrupted, it presses Exit to stop the printing and logs off.
"""
import argparse
import json
import os
import re
import select
import shlex
import signal
import subprocess
import sys
import time

# Soft keys F1 to F5 sit beside display rows 2 to 6, F6 to F10 to their right.
KEYS = {1: 0xe5, 2: 0xe7, 3: 0xc1, 4: 0xc3, 5: 0xf2,
        6: 0xe6, 7: 0xe8, 8: 0xc2, 9: 0xf3, 10: 0xc6}
MENU, MORE, LOG_OFF = 0xe3, 0xe4, 0xe1


def say(text):
    print(text, file=sys.stderr, flush=True)


class Legend:
    def __init__(self, port):
        import fcntl
        import struct
        import termios
        self.fcntl, self.struct, self.termios = fcntl, struct, termios
        self.fd = os.open(port, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
        self.saved = termios.tcgetattr(self.fd)
        self.lines = self.modem(termios.TIOCMGET)
        raw = [0, 0, termios.CS8 | termios.CREAD | termios.CLOCAL, 0,
               termios.B2400, termios.B2400, list(self.saved[6])]
        # Not 0: another program holding the port, such as a VM, would
        # read nothing, take it for a hang-up and stop listening.
        raw[6][termios.VMIN], raw[6][termios.VTIME] = 1, 0
        termios.tcsetattr(self.fd, termios.TCSANOW, raw)
        on = termios.TIOCM_DTR | termios.TIOCM_RTS
        self.modem(termios.TIOCMSET, self.lines | on)
        time.sleep(0.5)
        termios.tcflush(self.fd, termios.TCIFLUSH)
        self.rows = [''] * 7

    def modem(self, request, value=0):
        got = self.fcntl.ioctl(self.fd, request, self.struct.pack('I', value))
        return self.struct.unpack('I', got)[0]

    def close(self):
        self.modem(self.termios.TIOCMSET, self.lines)
        self.termios.tcsetattr(self.fd, self.termios.TCSADRAIN, self.saved)
        os.close(self.fd)

    def take(self):
        """What has arrived, or nothing if another program got it."""
        try:
            return os.read(self.fd, 4096)
        except BlockingIOError:
            return b''

    def send(self, *data):
        os.write(self.fd, bytes(data))

    def read(self, quiet=1.5, first=6.0, until=None):
        """Bytes until `until` appears, or the line has been quiet a while."""
        got = bytearray()
        wait = first
        while True:
            if not select.select([self.fd], [], [], wait)[0]:
                return bytes(got)
            got += self.take()
            wait = quiet
            if until and until in got:
                return bytes(got)

    def draw(self, data):
        for part in data.split(b'\x1b')[1:]:
            kind, body = part[:1], part[1:]
            if (kind in (b'A', b'a', b'N') and len(body) > 4
                    and 0 <= body[1] - 0x10 < 7):
                if kind == b'A' or body[1] == 0x10:
                    self.rows = [''] * 7
                text = re.sub(rb'\x13.', b'', body[5:])
                text = text.replace(b'\x00', b'')
                self.rows[body[1] - 0x10] = text.decode('latin1')

    def press(self, byte):
        self.send(byte)
        self.draw(self.read())

    def find(self, label):
        """The soft key beside this word on the screen, or None."""
        for n in range(2, 7):
            if self.rows[n][:12].strip() == label:
                return KEYS[n - 1]
            if self.rows[n][12:].strip() == label:
                return KEYS[n + 4]
        return None

    def screen(self):
        return '\n'.join('  |%-24s|' % row for row in self.rows)

    def expect(self, title):
        if not self.rows[0].startswith(title):
            raise SystemExit('expected the "%s" screen, have:\n%s'
                             % (title, self.screen()))

    def open(self, label):
        key = self.find(label)
        if key is None:
            raise SystemExit('no "%s" on this screen:\n%s'
                             % (label, self.screen()))
        self.press(key)

    def log_on(self):
        for attempt in (1, 2):
            self.send(0x0d)
            time.sleep(0.3)
            self.send(0x0d)
            if b'\x1bV' in self.read(quiet=1.0, first=4.0):
                break
        # Silence can also mean a session is still open, or was answered and
        # never started, so try ESC l 0 anyway. It does not always help.
        self.send(0x1b, ord('l'), ord('0'))
        reply = self.read()
        if not reply:
            raise SystemExit('no answer: is the system powered, '
                             'and WinSPM disconnected?')
        self.draw(reply)
        self.expect('SPM Main Menu')

    def log_off(self):
        self.send(MENU)
        self.read()
        self.send(LOG_OFF, 0x0d)
        self.read(first=2.0)

    def to_print_menu(self):
        self.open('Sys Program')
        self.expect('System Set-up')
        self.open('Exit')
        self.expect('System Programming')
        for _ in range(3):
            if self.find('Print') is not None:
                break
            self.press(MORE)
        self.open('Print')
        self.expect('Print (')

    def pages(self):
        """Each page of the Print menu in turn, from the one showing."""
        first = list(self.rows)
        for _ in range(5):
            yield
            if not self.rows[0].rstrip().endswith('>'):
                return
            self.press(MORE)
            self.expect('Print')
            if self.rows == first:
                return

    def report_names(self):
        names = []
        for _ in self.pages():
            for row in self.rows[2:]:
                words = (row[:12].strip(), row[12:].strip())
                names += [w for w in words if w not in ('', 'Exit')]
        return names

    def stop_print(self):
        """Press Exit on the progress screen and wait for the line to hush."""
        self.send(KEYS[5])
        end = time.time() + 30
        while time.time() < end and select.select([self.fd], [], [], 3)[0]:
            self.take()

    def receive(self, name, keep):
        """The bytes of a report, handed to keep() as they come in."""
        got, sent, started = bytearray(), 0, time.time()
        told = flushed = 0
        try:
            while got.find(b'\x1bP3', max(0, len(got) - 8192)) < 0:
                if not select.select([self.fd], [], [], 60)[0]:
                    raise SystemExit('%s: nothing for 60 s after %d characters'
                                     % (name, len(got)))
                got += self.take()
                if len(got) - sent >= 500 or time.time() - flushed > 5:
                    keep(bytes(got[sent:]), sent == 0)
                    sent, flushed = len(got), time.time()
                if time.time() - told > 30:
                    told = time.time()
                    say('  %s: %d characters, %d s'
                        % (name, len(got), told - started))
        except BaseException:
            try:
                keep(bytes(got[sent:]), sent == 0)
            except OSError:
                pass        # the other end of ssh has gone
            self.stop_print()
            raise
        return bytes(got)

    def report(self, name, keep):
        for _ in self.pages():
            key = self.find(name)
            if key is not None:
                break
        else:
            raise SystemExit('no report called "%s"' % name)
        self.send(key)
        offered = self.read(until=b'\x1bP1', first=10.0)
        if b'\x1bP1' not in offered:
            raise SystemExit('the system did not offer the report')
        self.draw(offered + self.read())
        self.send(0x1b, ord('P'), ord('2'))
        started = time.time()
        got = self.receive(name, keep)
        body, rest = got.split(b'\x1bP3', 1)
        self.draw(rest + self.read())
        self.send(0x1b, ord('P'), ord('4'))
        self.draw(self.read(first=3.0))
        say('  %s: done, %d characters in %d s'
            % (name, len(body), time.time() - started))
        return body


def plain(body):
    """The report as text: no padding, and no CR "A" at the start of lines."""
    text = body.replace(b'\0', b'')
    text = re.sub(rb'(^|\n|\x0c)\r+A', rb'\1', text)
    text = text.replace(b'\r', b'')
    return text.decode('latin1')


def others_using(port):
    users = []
    for pid in os.listdir('/proc'):
        if pid.isdigit() and int(pid) != os.getpid():
            try:
                for fd in os.listdir('/proc/%s/fd' % pid):
                    if os.path.realpath('/proc/%s/fd/%s' % (pid, fd)) == port:
                        with open('/proc/%s/comm' % pid) as f:
                            users.append('%s (%s)' % (f.read().strip(), pid))
                        break
            except OSError:
                pass
    return users


def fetch(port, names, result):
    """Talk to the Legend over this port and hand each result to result()."""
    users = others_using(os.path.realpath(port))
    if users:
        say('note: %s is also open by %s, which may take bytes meant for us'
            % (port, ', '.join(users)))

    def stopped(number, frame):
        raise SystemExit('stopped')

    signal.signal(signal.SIGTERM, stopped)
    signal.signal(signal.SIGHUP, stopped)
    legend = Legend(port)
    try:
        legend.log_on()
        try:
            legend.to_print_menu()
            if not names:
                result({'list': legend.report_names()})
                return
            for name in names:

                def keep(chunk, first, name=name):
                    result({'part': name, 'first': first,
                            'raw': chunk.decode('latin1')})

                body = legend.report(name, keep)
                result({'report': name, 'text': plain(body)})
        finally:
            legend.log_off()
    finally:
        legend.close()


def save(folder, result):
    if 'list' in result:
        print('\n'.join(result['list']))
        return
    os.makedirs(folder, exist_ok=True)
    name = result.get('report') or result['part']
    path = os.path.join(folder, re.sub(r'[^A-Za-z0-9]+', '-', name))
    if 'part' in result:
        with open(path + '.partial', 'wb' if result['first'] else 'ab') as f:
            f.write(result['raw'].encode('latin1'))
        return
    with open(path + '.txt', 'w', encoding='latin1', newline='\n') as f:
        f.write(result['text'])
    if os.path.exists(path + '.partial'):
        os.remove(path + '.partial')
    path += '.txt'
    lines = result['text'].count('\n')
    print('saved %s (%d lines)' % (path, lines), flush=True)


def arguments():
    env = os.environ.get
    p = argparse.ArgumentParser(
        description='Fetch Merlin Legend reports over serial.')
    p.add_argument('reports', nargs='*',
                   help='report names, as on the Print menu')
    p.add_argument('--list', action='store_true', help='list the report names')
    p.add_argument('--port', default=env('SPM_PORT', '/dev/ttyUSB0'))
    p.add_argument('--via', default=env('SPM_VIA'))
    p.add_argument('--system', default=env('SPM_SYSTEM', 'legend'))
    home = os.path.join('~', 'merlin-reports')
    p.add_argument('--data', default=env('SPM_DATA', home))
    p.add_argument('--remote', action='store_true', help=argparse.SUPPRESS)
    a = p.parse_args()
    if not a.list and not a.reports:
        p.error('name a report, or use --list')
    return a


def main():
    a = arguments()
    names = [] if a.list else a.reports
    if a.remote:
        # Sent here over ssh: one JSON line per result goes back.
        fetch(a.port, names, lambda got: print(json.dumps(got), flush=True))
        return
    folder = os.path.join(os.path.expanduser(a.data), a.system)
    if not a.via:
        if os.name != 'posix':
            sys.exit('the serial side needs Linux: use --via HOST')
        fetch(a.port, names, lambda got: save(folder, got))
        return
    ssh = r'C:\Windows\System32\OpenSSH\ssh.exe'
    if not os.path.exists(ssh):
        ssh = 'ssh'
    command = ['python3', '-', '--remote', '--port', a.port]
    command += ['--list'] if a.list else names
    with open(os.path.abspath(__file__), 'rb') as f:
        source = f.read()
    there = ' '.join(shlex.quote(c) for c in command)
    proc = subprocess.Popen([ssh, '-o', 'BatchMode=yes', a.via, there],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    proc.stdin.write(source)
    proc.stdin.close()
    for line in proc.stdout:
        save(folder, json.loads(line))
    sys.exit(proc.wait())


if __name__ == '__main__':
    main()
