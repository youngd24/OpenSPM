#!/usr/bin/env python3
"""Open menus below the current one, read every page, and back out. Look only.

  walk.py f7 f8 f9      for each key: press it, page with More, press Exit

Runs beside drive.py, with SPM_VM set and WinSPM showing Standard SPM. It presses
nothing but the keys named, More and Exit, and stops if Exit is missing or
does not lead back to the menu it started from.
"""
import sys

import drive


def press(name):
    rows, got = drive.step(*drive.BUTTONS[name], label=name)
    return drive.display(), got


def show(rows):
    for n, text in enumerate(rows):
        print('    %d |%-24s|' % (n, text))


def exit_key(rows):
    """The soft key beside the word Exit, or None."""
    for n in range(2, 7):
        if rows[n][:12].strip() == 'Exit':
            return 'f%d' % (n - 1)
        if rows[n][12:].strip() == 'Exit':
            return 'f%d' % (n + 4)
    return None


home = drive.display()
for key in sys.argv[1:]:
    rows, got = press(key)
    if not got or got.startswith(b'\x1bF2') or rows == home:
        print('%s: nothing opened' % key)
        continue
    pages = [rows]
    show(rows)
    while rows[0].rstrip().endswith('>') and len(pages) < 8:
        rows, _ = press('more')
        if rows == pages[0] or rows == pages[-1]:
            break
        pages.append(rows)
        show(rows)
    back = exit_key(rows)
    if not back:
        sys.exit('no Exit on this screen: stopping here')
    rows, _ = press(back)
    if rows != home:
        show(rows)
        sys.exit('Exit did not return to the starting menu: stopping here')
