# SPDX-License-Identifier: GPL-3.0-or-later
"""Talk to a Merlin Legend over its Admin port."""
import sys


class SpmError(Exception):
    """Something went wrong that the user should be told about."""


def say(text):
    """A note to the user, kept apart from results on standard output."""
    print(text, file=sys.stderr, flush=True)
