# Roadmap

What OpenSPM should do next. An ID stays with its item and is never reused. Priority is High, Medium or Low.

| ID | Priority | Item | Status |
|---|---|---|---|
| 1 | High | [Back up to a file](#1-back-up-to-a-file) | Planned |
| 2 | Medium | [Back up to the memory card](#2-back-up-to-the-memory-card) | Planned |
| 3 | Medium | [Reach 90% user interface functional protocol coverage](#3-user-interface-functional-protocol-coverage) | 27% |

Facts marked "guide" below are from the Release 6.1 system programming guide and have not been tried with OpenSPM.

## 1. Back up to a file

Download the system's programming and save it on the computer running OpenSPM, as WinSPM does. This is the Backup item on the main menu.

What we know:

- The system need not be idle, but extension programming is blocked while it runs (guide).
- It is XMODEM with a checksum, started with `ESC B 2` ([docs/protocol.md](docs/protocol.md#backup)).
- One seen was 72,448 bytes and took just under 6 minutes. It was not compressed, although the guide says it would be.
- Error logs are not part of a backup (guide).

To find out:

- What the four bytes after `ESC B 1` mean.
- Whether a file OpenSPM saves matches one WinSPM saves, and whether WinSPM accepts it.

Done when: OpenSPM saves a backup file that WinSPM accepts as its own.

## 2. Back up to the memory card

Have the system write a backup to the memory card in the processor module. On the console this is System, then Back/Restore, then Backup. WinSPM asks for a file name. It ranks below item 1 because a copy kept off the system is the safer one.

What we know (guide):

- It needs a PCMCIA memory card formatted as a translation card.
- There are three manual file names, which can be renamed (1 to 11 characters), and two automatic ones, which cannot. The factory names include the month and day.
- A name already in use is refused.
- The system can also back up to the card on its own, daily or weekly.
- On the one backup recorded, the main menu's Backup went straight to sending to the PC, with no choice of card. Possibly no card was fitted.

To find out:

- The screens, and the bytes for typing a file name. On the console, the dialpad gives the letters A to F, and line buttons 1 to 20 give G to Z (guide).
- How success and failure are reported.

Done when: OpenSPM writes a backup under a chosen name and confirms that it is on the card.

## 3. User interface functional protocol coverage

The share of the programming console's buttons that have been seen doing their job on a real system, not just sending a byte. There are 49: F1 to F10, Menu, More, Inspect, 20 line buttons, Drop, Flash, TopSP, Pause and 12 dialpad keys. WinSPM's own Quit, Convert, Help, Browse and Macro are not counted.

| Buttons | Count | Byte known | Seen working |
|---|---|---|---|
| F1 to F10 | 10 | 10 | 10 |
| Menu, More, Inspect | 3 | 3 | 3 |
| Line buttons | 20 | 20 | 0 |
| Dialpad | 12 | 12 | 0 |
| Drop, Flash, TopSP, Pause | 4 | 4 | 0 |
| **Total** | **49** | **49 (100%)** | **13 (27%)** |

Screens that take a name should prove the line buttons and the dialpad, which brings it to 45 of 49, or 92%. Item 2 needs one of them for the file name.

Done when: at least 45 of the 49 have been seen working.

## Care needed

- **Power:** turning the system off during a backup ends it and causes a cold start (guide). Check for scheduled power-offs first.
- **Formatting a card erases it.** OpenSPM should never do it unasked.
- **Restore is not on the roadmap.** A failed or interrupted restore erases the system's programming (guide).
- **Backup files are private.** They hold the whole configuration, access codes included.

## Done

- Fetch the system's printed reports over the Admin port. See [docs/reports.md](docs/reports.md).
