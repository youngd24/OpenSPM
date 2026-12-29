# SPDX-License-Identifier: GPL-3.0-or-later
"""What the programming console shows, and the bytes for its buttons."""
import re

# Soft keys F1 to F5 sit beside display rows 2 to 6, F6 to F10 to their right.
KEYS = {1: 0xe5, 2: 0xe7, 3: 0xc1, 4: 0xc3, 5: 0xf2,
        6: 0xe6, 7: 0xe8, 8: 0xc2, 9: 0xf3, 10: 0xc6}
MENU, MORE, LOG_OFF = 0xe3, 0xe4, 0xe1


class Screen:
    """The seven rows of the display."""

    def __init__(self):
        self.rows = [''] * 7

    def __str__(self):
        return '\n'.join('  |%-24s|' % row for row in self.rows)

    @property
    def title(self):
        return self.rows[0]

    def draw(self, data):
        """Apply what the system sent to the display."""
        for part in data.split(b'\x1b')[1:]:
            kind, body = part[:1], part[1:]
            if (kind in (b'A', b'a', b'N') and len(body) > 4
                    and 0 <= body[1] - 0x10 < 7):
                # ESC A clears the display; so does a write to the first row.
                if kind == b'A' or body[1] == 0x10:
                    self.rows = [''] * 7
                text = re.sub(rb'\x13.', b'', body[5:])
                text = text.replace(b'\x00', b'')
                self.rows[body[1] - 0x10] = text.decode('latin1')

    def find(self, label):
        """The soft key beside this word on the screen, or None."""
        for n in range(2, 7):
            if self.rows[n][:12].strip() == label:
                return KEYS[n - 1]
            if self.rows[n][12:].strip() == label:
                return KEYS[n + 4]
        return None
