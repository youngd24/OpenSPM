#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Work with a Merlin Legend over its Admin port, without WinSPM.

  python3 openspm.py get-reports --list           list the report types
  python3 openspm.py get-reports "Dial Plan" All  fetch these reports

  --port    serial port on the Admin cable (SPM_PORT; default /dev/ttyUSB0)
  --system  a name for the phone system (SPM_SYSTEM; default "legend")
  --data    where reports are saved (SPM_DATA; default ~/merlin-reports)

Run it on the Linux machine that has the cable. It needs only Python's
standard library. See docs/protocol.md for what goes over the line.

It presses only Sys Program, Exit, More, Print, the report's name and Menu,
each found by its word on the screen, and stops if the word is not there.
Nothing else may be using the port, and Print Opts must be set to PC Port.

A report is written to <name>.partial as it arrives, then saved as <name>.txt.
If the run is interrupted, it presses Exit to stop the printing and logs off.
"""
import argparse
import functools
import os
import sys

from spm import SpmError, console, files, reports


def get_reports(args):
    folder = os.path.join(os.path.expanduser(args.data), args.system)
    with console.session(args.port) as legend:
        reports.to_menu(legend)
        if args.list:
            print('\n'.join(reports.names(legend)))
            return
        os.makedirs(folder, exist_ok=True)
        for name in args.reports:
            path = os.path.join(folder, files.safe_name(name))
            keep = functools.partial(files.partial, path)
            text = reports.plain(reports.fetch(legend, name, keep))
            files.finish(path + '.txt', text.encode('latin1'))
            print('saved %s.txt (%d lines)' % (path, text.count('\n')),
                  flush=True)


def arguments(argv=None):
    env = os.environ.get
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--port', default=env('SPM_PORT', '/dev/ttyUSB0'),
                        help='serial port on the Admin cable')
    common.add_argument('--system', default=env('SPM_SYSTEM', 'legend'),
                        help='a name for the phone system')
    home = os.path.join('~', 'merlin-reports')
    common.add_argument('--data', default=env('SPM_DATA', home),
                        help='where files are saved')

    parser = argparse.ArgumentParser(
        description='Work with a Merlin Legend over its Admin port.')
    commands = parser.add_subparsers(dest='command', metavar='command',
                                     required=True)
    p = commands.add_parser('get-reports', parents=[common],
                            help='fetch printed reports')
    p.add_argument('reports', nargs='*',
                   help='report names, as on the Print menu')
    p.add_argument('--list', action='store_true', help='list the report names')
    p.set_defaults(run=get_reports)

    args = parser.parse_args(argv)
    if args.run is get_reports and not args.list and not args.reports:
        p.error('name a report, or use --list')
    return args


def main():
    args = arguments()
    try:
        args.run(args)
    except (SpmError, OSError) as error:
        sys.exit(str(error))


if __name__ == '__main__':
    main()
