# SPDX-License-Identifier: GPL-3.0-or-later
"""The serial port on the Admin cable: 2400 baud, 8N1. Linux only."""
import fcntl
import os
import select
import struct
import termios
import time


class Port:
    def __init__(self, path):
        self.fd = os.open(path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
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

    def modem(self, request, value=0):
        got = fcntl.ioctl(self.fd, request, struct.pack('I', value))
        return struct.unpack('I', got)[0]

    def close(self):
        """Put the port back as it was found."""
        self.modem(termios.TIOCMSET, self.lines)
        termios.tcsetattr(self.fd, termios.TCSADRAIN, self.saved)
        os.close(self.fd)

    def send(self, *data):
        os.write(self.fd, bytes(data))

    def wait(self, seconds):
        """Whether something arrives within this time."""
        return bool(select.select([self.fd], [], [], seconds)[0])

    def take(self):
        """What has arrived, or nothing if another program got it."""
        try:
            return os.read(self.fd, 4096)
        except BlockingIOError:
            return b''

    def read(self, quiet=1.5, first=6.0, until=None):
        """Bytes until `until` appears, or the line has been quiet a while."""
        got = bytearray()
        wait = first
        while True:
            if not self.wait(wait):
                return bytes(got)
            got += self.take()
            wait = quiet
            if until and until in got:
                return bytes(got)


def others_using(path):
    """Other programs on this machine that have the port open."""
    path = os.path.realpath(path)
    users = []
    for pid in os.listdir('/proc'):
        if pid.isdigit() and int(pid) != os.getpid():
            try:
                for fd in os.listdir('/proc/%s/fd' % pid):
                    if os.path.realpath('/proc/%s/fd/%s' % (pid, fd)) == path:
                        with open('/proc/%s/comm' % pid) as f:
                            users.append('%s (%s)' % (f.read().strip(), pid))
                        break
            except OSError:
                pass
    return users
