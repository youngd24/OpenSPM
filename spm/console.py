# SPDX-License-Identifier: GPL-3.0-or-later
"""Act as the programming console: log on, press buttons, read screens."""
import contextlib
import signal
import time

from spm import SpmError, say
from spm.port import Port, others_using
from spm.screen import LOG_OFF, MENU, MORE, Screen


class Console:
    def __init__(self, port):
        self.port = port
        self.screen = Screen()

    def press(self, byte):
        self.port.send(byte)
        self.screen.draw(self.port.read())

    def expect(self, title):
        if not self.screen.title.startswith(title):
            raise SpmError('expected the "%s" screen, have:\n%s'
                           % (title, self.screen))

    def open(self, label):
        """Press the soft key beside this word."""
        key = self.screen.find(label)
        if key is None:
            raise SpmError('no "%s" on this screen:\n%s'
                           % (label, self.screen))
        self.press(key)

    def pages(self, title):
        """Each page of a menu in turn, from the one showing."""
        first = list(self.screen.rows)
        for _ in range(5):
            yield
            if not self.screen.title.rstrip().endswith('>'):
                return
            self.press(MORE)
            self.expect(title)
            if self.screen.rows == first:
                return

    def log_on(self):
        for attempt in (1, 2):
            self.port.send(0x0d)
            time.sleep(0.3)
            self.port.send(0x0d)
            if b'\x1bV' in self.port.read(quiet=1.0, first=4.0):
                break
        # Silence can also mean a session is still open, or was answered and
        # never started, so try ESC l 0 anyway. It does not always help.
        self.port.send(0x1b, ord('l'), ord('0'))
        reply = self.port.read()
        if not reply:
            raise SpmError('no answer: is the system powered, '
                           'and WinSPM disconnected?')
        self.screen.draw(reply)
        self.expect('SPM Main Menu')

    def log_off(self):
        self.port.send(MENU)
        self.port.read()
        self.port.send(LOG_OFF, 0x0d)
        self.port.read(first=2.0)


STOPS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)


def _tell(text):
    """say(), from a signal handler, where the terminal may be busy or gone."""
    with contextlib.suppress(OSError, RuntimeError):
        say('\n' + text)


def _handle(handler):
    """Use this for every way of being stopped; return what was used before."""
    return {number: signal.signal(number, handler) for number in STOPS}


def _wait(number, frame):
    _tell('Still logging off, please wait...')


def _stopped(number, frame):
    # From here on only clean up: a second Ctrl-C must not cut that off.
    _handle(_wait)
    _tell('Stopping and logging off, please wait...')
    raise KeyboardInterrupt


@contextlib.contextmanager
def session(path):
    """A logged-on console. It is logged off however the work ends."""
    users = others_using(path)
    if users:
        say('note: %s is also open by %s, which may take bytes meant for us'
            % (path, ', '.join(users)))
    before = _handle(_stopped)
    port = Port(path)
    try:
        console = Console(port)
        # Log off even if logging on failed: it may have got part way,
        # and a session left open can stop the next one.
        try:
            console.log_on()
            yield console
        finally:
            _handle(_wait)
            console.log_off()
    finally:
        port.close()
        for number, handler in before.items():
            signal.signal(number, handler)
