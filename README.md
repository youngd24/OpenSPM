# OpenSPM

Talk to an AT&T / Lucent / Avaya Merlin Legend over its Admin port without WinSPM, which runs only on old versions of Windows.

<p align="center">
  <img src="docs/images/legend-cabinet.jpg" width="500" alt="Two wall-mounted Merlin Legend control units with their processor, line and telephone modules">
</p>

The Legend is still a good phone system. The hard part today is finding something that can run its programming software. OpenSPM needs only a serial cable and Python.

## What it does

| Task | State |
|---|---|
| Fetch the system's printed reports as text files | Works |
| Show the software version | Works |
| Back up the programming to a file | [Planned](ROADMAP.md#1-back-up-to-a-file); the [protocol](docs/protocol.md#backup) is worked out |
| Back up to the memory card | [Planned](ROADMAP.md#2-back-up-to-the-memory-card) |

It is early. It has been tried on one Merlin Legend, release 6.1 V11.1, Hybrid/PBX, where a Dial Plan report fetched this way was identical to what WinSPM 9.0 received. It runs on Linux; the Merlin Magix is untested.

## The console it pretends to be

<p align="center">
  <img src="docs/images/mlx-20l.jpg" width="600" alt="A Lucent MLX-20L display telephone">
</p>

This is an MLX-20L, the 34-button telephone that WinSPM emulates on screen: 14 buttons around the display and 20 line buttons. OpenSPM presses buttons on it too, one byte at a time over the serial line, and reads what the display would show.

To fetch reports it presses only Sys Program, Exit, More, Print, the report's name and Menu; to read the version, Maintenance, System, Inventory and Menu. It finds each by the word on the screen, and stops if the word is not there.

## What you need

- A serial cable from a Linux machine to the Legend's Admin port (a 355A adapter and a USB serial cable work).
- Python 3 on that machine. Nothing else to install.
- Print Opts on the Legend set to PC Port.
- Nothing else using the serial port. If WinSPM runs in a virtual machine on the same computer, shut it down first: once it has connected, it goes on reading the port and takes the replies. OpenSPM may not be able to warn you, because it cannot always see another user's open port.

## Use

Run it on the machine with the cable. `openspm.py` has two subcommands: `get-reports`, and `get-sysversion` (or `--get-sysversion`), which logs on, shows the software version and logs off. The second makes a quick check that the cable and system work.

```
python3 openspm.py --get-sysversion
python3 openspm.py get-reports --list
python3 openspm.py get-reports "Dial Plan"
python3 openspm.py get-reports --system office All
```

| Option | Environment | Default | Means |
|---|---|---|---|
| `--port` | `SPM_PORT` | `/dev/ttyUSB0` | the serial port |
| `--system` | `SPM_SYSTEM` | `legend` | folder name that keeps one system's reports apart from another's; `--port` picks the system you talk to |
| `--data` | `SPM_DATA` | `~/merlin-reports` | where reports are saved |

With more than one system on a computer, give `--port` a name from `/dev/serial/by-id/`. The `ttyUSB` numbers can change after a restart or replug, and two systems on the same release look alike to `--get-sysversion`.

Large reports take many minutes, and All can take hours: fetch the sections you need instead. A report is written to `<name>.partial` as it arrives and becomes `<name>.txt` when complete. If the run is interrupted, the script presses Exit to stop the printing and logs off.

Trunk Info and Ext Info ask a question before printing, which the script cannot answer yet.

## Working on it

The tests need no phone system: `python3 -m unittest`. The code that talks to the Legend is in `spm/`, ready for the next subcommand to use.

To learn something new about the protocol by watching WinSPM do it, see [tools/winspm](tools/winspm/README.md).

## Your reports are sensitive

They describe your phone system in full and may include passwords and remote access codes. Keep them out of public places, this repo included.

## If the system stops answering

Quit every program that has the port open, turn the system off, wait a few seconds, and turn it on again. This drops all calls. Never do it during a backup or restore.

## Documentation

- [ROADMAP.md](ROADMAP.md): what is planned next.
- [docs/reports.md](docs/reports.md): report sizes, which are worth fetching regularly, and what we learned fetching them.
- [docs/backup.md](docs/backup.md): what is in a backup file.
- [docs/protocol.md](docs/protocol.md): what goes over the serial line, and the byte for each button.
- [docs/menus.md](docs/menus.md): the programming menus, as seen on a system.
- [docs/menu-tree.md](docs/menu-tree.md): where every menu leads, from the manuals as well.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).

Worked out by watching the serial line. This project is not affiliated with or endorsed by Avaya, Lucent or AT&T.
