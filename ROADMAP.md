# Roadmap

What OpenSPM should do next. An ID stays with its item and is never reused. Priority is High, Medium or Low.

| ID | Priority | Item | Status |
|---|---|---|---|
| 1 | High | [Back up to a file](#1-back-up-to-a-file) | Planned |
| 2 | Medium | [Back up to the memory card](#2-back-up-to-the-memory-card) | Planned |

Facts marked "guide" below are from the Release 6.1 system programming guide and have not been tried with OpenSPM.

## 1. Back up to a file

Download the system's programming and save it on the computer running OpenSPM, as WinSPM does. This is the Backup item on the main menu.

What we know:

- The system need not be idle, but extension programming is blocked while it runs (guide).
- Backup files from Release 1.1 and later are compressed, about 70,000 to 85,000 bytes (guide). At 2400 baud that is at least 5 minutes.
- Error logs are not part of a backup (guide).

To find out:

- What goes over the line. Reports are plain text; a backup is binary and may use a transfer protocol.
- Whether a file OpenSPM saves matches one WinSPM saves, and whether WinSPM accepts it.

Done when: OpenSPM saves a backup file that WinSPM accepts as its own.

## 2. Back up to the memory card

Have the system write a backup to the memory card in the processor module. On the console this is System, then Back/Restore, then Backup. WinSPM asks for a file name. It ranks below item 1 because a copy kept off the system is the safer one.

What we know (guide):

- It needs a PCMCIA memory card formatted as a translation card.
- There are three manual file names, which can be renamed (1 to 11 characters), and two automatic ones, which cannot. The factory names include the month and day.
- A name already in use is refused.
- The system can also back up to the card on its own, daily or weekly.

To find out:

- The screens, and the bytes for typing a file name. On the console, letters past F are typed with the line buttons.
- How success and failure are reported.

Done when: OpenSPM writes a backup under a chosen name and confirms that it is on the card.

## Care needed

- **Power:** turning the system off during a backup ends it and causes a cold start (guide). Check for scheduled power-offs first.
- **Formatting a card erases it.** OpenSPM should never do it unasked.
- **Restore is not on the roadmap.** A failed or interrupted restore erases the system's programming (guide).
- **Backup files are private.** They hold the whole configuration, access codes included.

## Done

- Fetch the system's printed reports over the Admin port. See [docs/reports.md](docs/reports.md).
