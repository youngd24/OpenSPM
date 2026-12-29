# OpenSPM

Talk to an AT&T / Lucent / Avaya Merlin Legend over its Admin port without WinSPM, which runs only on old versions of Windows.

So far it does one thing: it fetches the system's printed reports and saves them as text files.

## Status

Early. Tried on one Merlin Legend, release 6.1 V11.1, Hybrid/PBX. A Dial Plan report fetched this way was identical to what WinSPM 9.0 received. It has been run from Windows with `--via` a Linux host; running it directly on Linux is untested, and so is the Merlin Magix.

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

The line runs at 2400 baud, so large reports take many minutes.

## What it presses

The script acts as the programming console. It presses only Sys Program, Exit, More, Print, the report's name and Menu, finds each by the word on the screen, and stops if the word is not there.

## Your reports are sensitive

They describe your phone system in full and may include passwords and remote access codes. Keep them out of public places, this repo included.

## Notes on the protocol

- [docs/protocol.md](docs/protocol.md): what goes over the serial line, and the byte for each button.
- [docs/menus.md](docs/menus.md): the programming menus.

Worked out by watching the serial line. This project is not affiliated with or endorsed by Avaya, Lucent or AT&T.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
