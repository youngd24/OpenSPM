# SPDX-License-Identifier: GPL-3.0-or-later
"""The reports on the Print menu."""
import re
import time

from spm import SpmError, say
from spm.screen import KEYS, MORE

END = b'\x1bP3'


def to_menu(console):
    """From the main menu to the Print menu."""
    console.open('Sys Program')
    console.expect('System Set-up')
    console.open('Exit')
    console.expect('System Programming')
    for _ in range(3):
        if console.screen.find('Print') is not None:
            break
        console.press(MORE)
    console.open('Print')
    console.expect('Print (')


def names(console):
    """The reports the Print menu offers."""
    found = []
    for _ in console.pages('Print'):
        for row in console.screen.rows[2:]:
            words = (row[:12].strip(), row[12:].strip())
            found += [w for w in words if w not in ('', 'Exit')]
    return found


def stop(port):
    """Press Exit on the progress screen and wait for the line to hush."""
    port.send(KEYS[5])
    end = time.time() + 30
    while time.time() < end and port.wait(3):
        port.take()


def receive(port, name, keep):
    """Everything up to the end of a report, handed to keep() as it comes."""
    got, sent, started = bytearray(), 0, time.time()
    told = flushed = 0
    try:
        while got.find(END, max(0, len(got) - 8192)) < 0:
            if not port.wait(60):
                raise SpmError('%s: nothing for 60 s after %d characters'
                               % (name, len(got)))
            got += port.take()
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
            pass        # nowhere to write to; stopping matters more
        stop(port)
        raise
    return bytes(got)


def fetch(console, name, keep):
    """The bytes of one report. The Print menu must be showing."""
    port, screen = console.port, console.screen
    for _ in console.pages('Print'):
        key = screen.find(name)
        if key is not None:
            break
    else:
        raise SpmError('no report called "%s"' % name)
    port.send(key)
    offered = port.read(until=b'\x1bP1', first=10.0)
    if b'\x1bP1' not in offered:
        raise SpmError('the system did not offer the report')
    screen.draw(offered + port.read())
    port.send(0x1b, ord('P'), ord('2'))
    started = time.time()
    got = receive(port, name, keep)
    body, rest = got.split(END, 1)
    screen.draw(rest + port.read())
    port.send(0x1b, ord('P'), ord('4'))
    screen.draw(port.read(first=3.0))
    say('  %s: done, %d characters in %d s'
        % (name, len(body), time.time() - started))
    return body


def plain(body):
    """The report as text: no padding, and no CR "A" at the start of lines."""
    text = body.replace(b'\0', b'')
    text = re.sub(rb'(^|\n|\x0c)\r+A', rb'\1', text)
    text = text.replace(b'\r', b'')
    return text.decode('latin1')
