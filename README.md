# OpenSPM

Talk to an AT&T / Lucent / Avaya Merlin Legend over its Admin port without WinSPM, which runs only on old versions of Windows.

So far it does one thing: it fetches the system's printed reports and saves them as text files.

## Status

Early. Tried on one Merlin Legend, release 6.1 V11.1, Hybrid/PBX. A Dial Plan report fetched this way was identical to what WinSPM 9.0 received. It has been run from Windows with `--via` a Linux host; running it directly on Linux is untested, and so is the Merlin Magix.

What is planned next is in [ROADMAP.md](ROADMAP.md).

## What you need

- A serial cable from a Linux machine to the Legend's Admin port (a 355A adapter and a USB serial cable work).
- Python 3 on that machine. Nothing else to install.
- Print Opts on the Legend set to PC Port.
- Nothing else using the serial port.

## Use

```
python3 get_reports.py --list
python3 get_reports.py "Dial Plan"
python3 get_reports.py --via user@linuxhost --system office All
```

| Option | Environment | Default | Means |
|---|---|---|---|
| `--port` | `SPM_PORT` | `/dev/ttyUSB0` | the serial port |
| `--via` | `SPM_VIA` | | ssh to the Linux host with the cable |
| `--system` | `SPM_SYSTEM` | `legend` | your name for the phone system |
| `--data` | `SPM_DATA` | `~/merlin-reports` | where reports are saved |

Large reports take many minutes, and All can take hours: fetch the sections you need instead. A report is written to `<name>.partial` as it arrives and becomes `<name>.txt` when complete. If the run is interrupted, the script presses Exit to stop the printing and logs off.

Trunk Info and Ext Info ask a question before printing, which the script cannot answer yet.

## What it presses

The script acts as the programming console. It presses only Sys Program, Exit, More, Print, the report's name and Menu, finds each by the word on the screen, and stops if the word is not there.

## Your reports are sensitive

They describe your phone system in full and may include passwords and remote access codes. Keep them out of public places, this repo included.

## Notes

- [docs/reports.md](docs/reports.md): report sizes, which are worth fetching regularly, and what we learned fetching them.
- [docs/protocol.md](docs/protocol.md): what goes over the serial line, and the byte for each button.
- [docs/menus.md](docs/menus.md): the programming menus.

Worked out by watching the serial line. This project is not affiliated with or endorsed by Avaya, Lucent or AT&T.

## If the system stops answering

Quit every program that has the port open, turn the system off, wait a few seconds, and turn it on again. This drops all calls. Never do it during a backup or restore.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
