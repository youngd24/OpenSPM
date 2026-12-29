#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Work with a Merlin Legend over its Admin port, without WinSPM.

  python3 openspm.py get-reports --list           list the report types
  python3 openspm.py get-reports "Dial Plan" All  fetch these reports
  python3 openspm.py --get-sysversion             show the software version

  --port    serial port on the Admin cable (SPM_PORT; default /dev/ttyUSB0)
  --system  folder name for this system's files (SPM_SYSTEM; default "legend")
  --data    where reports are saved (SPM_DATA; default ~/merlin-reports)

Run it on the Linux machine that has the cable. It needs only Python's
standard library. See docs/protocol.md for what goes over the line.

To fetch reports it presses only Sys Program, Exit, More, Print, the report's
name and Menu; for the version, Maintenance, System, Inventory and Menu. Each
is found by its word on the screen, and it stops if the word is not there.
Nothing else may be using the port, and Print Opts must be set to PC Port.

A report is written to <name>.partial as it arrives, then saved as <name>.txt.
If the run is interrupted, it presses Exit to stop the printing and logs off.
"""
import argparse
import functools
import os
import sys

from spm import SpmError, console, files, inventory, reports, say


EXAMPLES = """examples:
  python3 openspm.py get-reports --list
  python3 openspm.py get-reports "Dial Plan"
  python3 openspm.py get-reports "Auth Code" "BRI Info"
  python3 openspm.py get-reports --system office All
  python3 openspm.py --get-sysversion

Report names are as on the Print menu. Quote those with spaces."""


class Parser(argparse.ArgumentParser):
    """Show the examples with the help, and with every mistake."""

    def __init__(self, **options):
        options.setdefault('epilog', EXAMPLES)
        options.setdefault('formatter_class',
                           argparse.RawDescriptionHelpFormatter)
        super().__init__(**options)

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(2, '%s: error: %s\n\n%s\n'
                  % (self.prog, message, self.epilog))


def get_reports(args):
    if args.list:
        say('Gathering list (this could take a minute to complete)...')
        with console.session(args.port) as legend:
            reports.to_menu(legend)
            found = reports.names(legend)
        print('\n'.join(found))
        return
    folder = os.path.join(os.path.expanduser(args.data), args.system)
    with console.session(args.port) as legend:
        reports.to_menu(legend)
        os.makedirs(folder, exist_ok=True)
        for name in args.reports:
            path = os.path.join(folder, files.safe_name(name))
            keep = functools.partial(files.partial, path)
            text = reports.plain(reports.fetch(legend, name, keep))
            files.finish(path + '.txt', text.encode('latin1'))
            print('saved %s.txt (%d lines)' % (path, text.count('\n')),
                  flush=True)


def get_sysversion(args):
    with console.session(args.port) as legend:
        say('Connected')
        found = inventory.version(legend)
        say('Logging off...')
    say('Logged off')
    print(found)


def arguments(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv[:1] == ['--get-sysversion']:    # may be written as an option
        argv[0] = 'get-sysversion'
    env = os.environ.get
    port = argparse.ArgumentParser(add_help=False)
    port.add_argument('--port', default=env('SPM_PORT', '/dev/ttyUSB0'),
                      help='serial port on the Admin cable '
                           '(SPM_PORT; default %(default)s)')
    common = argparse.ArgumentParser(add_help=False, parents=[port])
    common.add_argument('--system', default=env('SPM_SYSTEM', 'legend'),
                        help='folder name for this system\'s files '
                             '(SPM_SYSTEM; default %(default)s)')
    home = os.path.join('~', 'merlin-reports')
    common.add_argument('--data', default=env('SPM_DATA', home),
                        help='files go in DATA/SYSTEM '
                             '(SPM_DATA; default %(default)s)')

    parser = Parser(
        description='Work with a Merlin Legend over its Admin port.')
    commands = parser.add_subparsers(dest='command', metavar='command',
                                     required=True)
    p = commands.add_parser('get-reports', parents=[common],
                            help='fetch printed reports')
    p.add_argument('reports', nargs='*',
                   help='report names, as on the Print menu')
    p.add_argument('--list', action='store_true', help='list the report names')
    p.set_defaults(run=get_reports)

    v = commands.add_parser('get-sysversion', parents=[port],
                            help='show the software version')
    v.set_defaults(run=get_sysversion)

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
    except KeyboardInterrupt:
        sys.exit(130)


if __name__ == '__main__':
    main()
