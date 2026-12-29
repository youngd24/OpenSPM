# SPDX-License-Identifier: GPL-3.0-or-later
"""Save what comes from the system, keeping what arrived if a run fails."""
import os
import re


def safe_name(name):
    """A file name for something named on a menu."""
    return re.sub(r'[^A-Za-z0-9]+', '-', name)


def partial(path, chunk, first):
    """Add to <path>.partial, starting it afresh on the first chunk."""
    with open(path + '.partial', 'wb' if first else 'ab') as f:
        f.write(chunk)


def finish(path, data):
    """Write the finished file and drop the partial one."""
    with open(path, 'wb') as f:
        f.write(data)
    unfinished = os.path.splitext(path)[0] + '.partial'
    if os.path.exists(unfinished):
        os.remove(unfinished)
