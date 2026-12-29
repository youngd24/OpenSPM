# Standard SPM on the wire

This file is only for what goes over the wire: the bytes, who sends them, and how they are framed. What menus, screens and reports mean belongs in [menus.md](menus.md) and [reports.md](reports.md). Some of that is still here and is to be moved.

Seen between WinSPM 9.0 and a Merlin Legend, release 6.1 V11.1 in Hybrid/PBX mode. Byte values are hex.

The PC is a dumb copy of the system programming console: it sends one byte per button, and the Legend sends back what the console would show. 2400 baud, 8 data bits, no parity, 1 stop bit, no flow control.

## A session

| Who | Sends | Meaning |
|---|---|---|
| PC | `0d 0d` | two carriage returns; presumably so the Legend can match the speed |
| Legend | `1b 56 06` (`ESC V`) | ready |
| PC | `1b 6c 30` (`ESC l 0`) | start programming |
| Legend | screens | the main menu |
| PC | one byte per button | |
| PC | `e1 0d` | log off |

WinSPM adds keystrokes of its own: after connecting it presses its way to the access log (`e3 e6 e5 c3`), and leaving its Standard SPM view it sets the display language to English (`e3 c6 e5 e3`).

Its "read data on connect" is the same thing: it walks the menus by sending button bytes and reads the screens. There is no separate data protocol.

The system does not always answer `0d` with `ESC V`, for instance when a session is still open or was answered and never started. Its states are not fully understood. Seen on 2026-12-28: after a WinSPM Disconnect, `ESC l 0` brought the main menu with no `ESC V`, and WinSPM hung waiting; another time `ESC l 0` got nothing and `e3` brought the main menu. `e3`, then `e1 0d`, logs off.

## What the Legend sends

Each item starts with `ESC` (`1b`).

| Item | Form | Meaning |
|---|---|---|
| `ESC A` | `00 row 00 13 attr text 00` | clear the display and write a row |
| `ESC a` | the same | write a row |
| `ESC N` | `00 row 00 13`, then cells of `13 attr` + 6 characters | a row in four cells |
| `ESC L` | `01` `b01Gof`, `01` `b01Rof` | line lights: button 1, green off, red off |
| `ESC F` | `2` 00 | that button does nothing here |
| `ESC F` | `4OFF Tone` 00 | a tone or status; meaning not known |
| `ESC S` | three bytes | ends a screen; their meaning is not known |

The display is 7 rows of 24 characters. Rows are numbered `10` to `16`. The attribute byte looks to be `25` for a title, `24` for ordinary text, `22` for the highlighted choice and `21` in cells (assumed from what WinSPM showed).

## Reports

Print (System Programming, More, F3) sends a report back over this port when Print Opts is set to PC Port. Seen with the Dial Plan report:

| Who | Sends | Meaning |
|---|---|---|
| PC | the button for the report | |
| Legend | `ESC P 1` and a "Print in Progress" screen | a report is waiting |
| PC | `ESC P 2` | send it |
| Legend | the report | plain text: no blocks, checksums or compression |
| Legend | `ESC P 3`, a tone, then the Print menu | end of report |
| PC | `ESC P 4` | received |

The Exit button (`f2`) during the report stops it, with no `ESC P 3`. The report can hold form feeds, tabs and runs of NUL padding; see [reports.md](reports.md).

Dial Plan was 10,961 characters in 221 lines and took about two minutes, so the Legend sends more slowly than the line could carry. The All report can take 10 to 15 minutes. Lines start with a carriage return (most with `0d 41`, "A" after it) and end with a line feed.

The Print menu has three pages; the top line ending in `>` means More leads to another. Page 1: All, SysSet-up, Dial Plan, Labels, Trunk Info, T1 Info, PRI Info, RmoteAccess, Oper Info. Page 2: AllowList, AllowListTo, DisallowLst, DisallowTo, ARS, Ext Direct, Sys Direct, Group Page, Ext Info. Page 3: GrpCoverage, Grp Calling, NightServce, Call Pickup, Error Log, Auth Code, BRI Info, NonLcl UDP, Service Obs.

## Backup

Backup (F2 on the main menu) sends the programming to the PC with XMODEM. Seen once, on 2026-12-28.

| Who | Sends | Meaning |
|---|---|---|
| PC | `e7` | Backup |
| Legend | `1b 42 31` (`ESC B 1`), then `05 19 02 4b` | a backup is ready; the four bytes are not understood |
| PC | `1b 42 32` (`ESC B 2`), then `15` (NAK) | send it, XMODEM with a checksum |
| Legend | blocks: `01`, number, 255 minus number, 128 bytes, 1-byte sum | the PC answers each with `06` |
| Legend and PC | `04`, `15`, `04`, `06` | end of file |
| Legend | `1b 42 33` (`ESC B 3`) | backup done |
| PC | `1b 42 34 0d` (`ESC B 4`) | received; the main menu comes back. WinSPM sent this when OK was clicked on "Backup complete" |

It was 72,448 bytes in 566 blocks, none resent, in just under 6 minutes. The guide says backups from release 1.1 are compressed, but this one was not: the posted messages read as plain text in it, and zlib takes it to 2,822 bytes. Treat a backup as holding passwords and codes. Going straight to the transfer, the Legend offered no choice of the memory card.

## Buttons

The names are WinSPM's. F1 to F5 sit beside display rows 3 to 7 on the left, F6 to F10 on the right, and select the word beside them.

| Button | Byte | Button | Byte |
|---|---|---|---|
| F1 | `e5` | F6 | `e6` |
| F2 | `e7` | F7 | `e8` |
| F3 | `c1` | F8 | `c2` |
| F4 | `c3` | F9 | `f3` |
| F5 | `f2` | F10 | `c6` |
| Menu | `e3` | More | `e4` |
| Inspect | `e2` | Drop | `ef` |
| Flash | `ee` | TopSP | `ea` |
| Pause | `f0` | log off | `e1` |

| Line button | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Byte | `d7` | `d3` | `cf` | `cb` | `c7` | `d8` | `d4` | `d0` | `cc` | `c8` |

| Line button | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Byte | `d9` | `d5` | `d1` | `f4` | `c9` | `da` | `d6` | `d2` | `ce` | `ca` |

The dialpad sends plain characters: `0` to `9`, `*` and `#`.

Not mapped: WinSPM's Help, Browse and Macro, which are assumed to be its own tools like Convert (Convert sends nothing). `e1` is what Disconnect sends; WinSPM's Quit only leaves its view.
