#!/usr/bin/env python3
"""Click in the WinSPM VM and show what it and the phone system then said.

Runs on the Proxmox host as root, beside record.sh, with SPM_VM set to the
VM's number. Screenshots and mouse events go through its QEMU control socket.

  drive.py shot NAME              screenshot to NAME.png
  drive.py click X Y "LABEL"      click, wait for the wire to go quiet, report
  drive.py key f1 more            press buttons on the Standard SPM screen

Each click is added to steps.jsonl with the bytes that followed it.
"""
import datetime
import json
import os
import re
import socket
import sys
import time

VMID = os.environ.get('SPM_VM', '')
WIDTH, HEIGHT = 1024, 768
HERE = os.path.dirname(os.path.abspath(__file__))
WIRE = os.path.join(HERE, 'wire.strace')
STEPS = os.path.join(HERE, 'steps.jsonl')


class Qmp:
    def __init__(self):
        if not VMID.isdigit():
            sys.exit('set SPM_VM to the number of the VM that runs WinSPM')
        self.s = socket.socket(socket.AF_UNIX)
        self.s.settimeout(15)
        self.s.connect('/var/run/qemu-server/%s.qmp' % VMID)
        self.f = self.s.makefile('rb')
        self.f.readline()
        self.run('qmp_capabilities')

    def run(self, command, **arguments):
        message = {'execute': command}
        if arguments:
            message['arguments'] = arguments
        self.s.sendall(json.dumps(message).encode() + b'\n')
        while True:
            reply = json.loads(self.f.readline())
            if 'error' in reply:
                sys.exit('QEMU: %s' % reply['error']['desc'])
            if 'return' in reply:
                return reply['return']


def shot(name):
    path = os.path.join(HERE, name + '.png')
    Qmp().run('screendump', filename=path, format='png')


def click(x, y):
    q = Qmp()

    def send(*events):
        q.run('input-send-event', events=list(events))

    across, down = x * 32767 // (WIDTH - 1), y * 32767 // (HEIGHT - 1)
    send({'type': 'abs', 'data': {'axis': 'x', 'value': across}},
         {'type': 'abs', 'data': {'axis': 'y', 'value': down}})
    time.sleep(0.2)
    send({'type': 'btn', 'data': {'button': 'left', 'down': True}})
    time.sleep(0.1)
    send({'type': 'btn', 'data': {'button': 'left', 'down': False}})


def wire_since(offset):
    """[direction, bytes] runs recorded after this offset in the strace log."""
    runs = []
    with open(WIRE, encoding='ascii', errors='replace') as f:
        f.seek(offset)
        for line in f:
            call = re.search(r' (?:<\.\.\. )?(readv|writev|read|write)\b', line)
            if not call:
                continue
            data = bytes(int(h, 16) for h in re.findall(r'\\x([0-9a-f]{2})', line))
            direction = 'pc' if call.group(1).startswith('w') else 'sys'
            if direction == 'sys':
                done = re.search(r'= (\d+)', line)
                if done:
                    data = data[:int(done.group(1))]
            if not data:
                continue
            if runs and runs[-1][0] == direction:
                runs[-1][1] += data
            else:
                runs.append([direction, data])
    return runs


def screen_text(data):
    """What the phone system drew, one line of output per thing drawn."""
    out, lights = [], []
    for part in data.split(b'\x1b')[1:]:
        kind, body = part[:1], part[1:]
        if kind in (b'A', b'a', b'N') and len(body) > 4:
            row, text = body[1] - 0x10, body[5:]
            text = re.sub(rb'\x13.', b'', text).replace(b'\x00', b'')
            out.append('%s%d |%s|' % (kind.decode(), row, text.decode('latin1')))
        elif kind == b'L':
            lights.append(body[1:].decode('latin1'))
        else:
            out.append('ESC %s %r' % (kind.decode('latin1'), body))
    if lights:
        out.insert(0, 'lights: ' + ' '.join(lights))
    return out


def wait_quiet(start, first=4.0, quiet=1.5, limit=40.0):
    began = last = time.time()
    size = start
    while time.time() - began < limit:
        time.sleep(0.2)
        now = os.path.getsize(WIRE)
        if now != size:
            size, last = now, time.time()
        elif time.time() - last > (quiet if size != start else first):
            return


# The soft keys on WinSPM 9's Standard SPM screen, in a 1024x768 desktop. F1 to
# F5 sit beside display rows 2 to 6 on the left, F6 to F10 on the right.
LEFT, RIGHT = (194, 219, 245, 270, 295), (194, 220, 245, 271, 296)
BUTTONS = {'quit': (296, 144), 'menu': (295, 169),
           'more': (644, 144), 'inspect': (644, 169)}
BUTTONS.update({'f%d' % (n + 1): (295, y) for n, y in enumerate(LEFT)})
BUTTONS.update({'f%d' % (n + 6): (644, y) for n, y in enumerate(RIGHT)})


def display():
    """The seven display rows as they stand now, from the whole recording."""
    rows = [''] * 7
    for direction, data in wire_since(0):
        if direction != 'sys':
            continue
        for part in data.split(b'\x1b')[1:]:
            kind, body = part[:1], part[1:]
            if (kind in (b'A', b'a', b'N') and len(body) > 4
                    and 0 <= body[1] - 0x10 < 7):
                # ESC A clears; so does a write to the first row.
                if kind == b'A' or body[1] == 0x10:
                    rows = [''] * 7
                text = re.sub(rb'\x13.', b'', body[5:]).replace(b'\x00', b'')
                rows[body[1] - 0x10] = text.decode('latin1')
    return rows


def step(x, y, label):
    start = os.path.getsize(WIRE)
    when = datetime.datetime.now().strftime('%H:%M:%S.%f')
    click(x, y)
    wait_quiet(start)
    runs = wire_since(start)
    sent = b''.join(b for d, b in runs if d == 'pc')
    got = b''.join(b for d, b in runs if d == 'sys')
    rows = display()
    with open(STEPS, 'a') as f:
        f.write(json.dumps({'time': when, 'x': x, 'y': y, 'label': label,
                            'screen': rows,
                            'wire': [[d, b.hex()] for d, b in runs]}) + '\n')
    print('%s -> sent [%s], got %d bytes' % (label, sent.hex(' '), len(got)))
    return rows, got


def main():
    command = sys.argv[1]
    if command == 'shot':
        shot(sys.argv[2])
    elif command == 'key':
        for name in sys.argv[2:]:
            rows, got = step(*BUTTONS[name.lower()], label=name)
            if not got:
                print('    (no answer)')
            elif got.startswith(b'\x1bF2'):
                print('    (not accepted)')
            else:
                for n, text in enumerate(rows):
                    print('    %d |%-24s|' % (n, text))
    else:
        rows, got = step(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
        for line in screen_text(got):
            print('   ', line)


if __name__ == '__main__':
    main()
