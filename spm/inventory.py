# SPDX-License-Identifier: GPL-3.0-or-later
"""What the system says it is made of."""
import re

from spm import SpmError


def version(console):
    """The software release and version, such as "LEGEND 6.1 V11.1".

    Call with the main menu showing. It only reads: Maintenance, System,
    Inventory, where the first screen is the processor's.
    """
    console.open('Maintenance')
    console.expect('Maintenance')
    console.open('System')
    console.expect('System:')
    console.open('Inventory')
    console.expect('System Inventory')
    for row in console.screen.rows[1:]:
        if re.search(r'\bV\d+\.\d+', row):
            return row.strip()
    raise SpmError('no version on this screen:\n%s' % console.screen)
