# Programming menus

Read from a Merlin Legend, release 6.1 V11.1 in Hybrid/PBX mode, by opening each menu and backing out. The key is the WinSPM soft key that selects the word; bytes are in [protocol.md](protocol.md). F1 to F5 sit beside display rows 3 to 7 on the left, F6 to F10 on the right. A second or third page is reached with More, and a title ending in `>` has one.

This file is only what was seen on the system. For where every menu leads, from the manuals as well, see [menu-tree.md](menu-tree.md).

## Main menu

| Key | Item | Key | Item |
|---|---|---|---|
| F1 | Sys Program | F6 | Maintenance |
| F2 | Backup | F7 | Restore |
| F3 | Boards | F8 | Pass-Thru |
| F4 | Print Opts | F9 | Password |
| F5 | Monitor | F10 | Language |

- **Sys Program** first shows "System Set-up: Review and Exit" (type, mode, operators). Exit there (F5) leads to System Programming.
- **Print Opts:** SMDR Port (F1), PC Port (F2), Exit (F5).
- **Language:** English (F1), French (F2), Spanish (F3), Exit (F5).
- **Backup** (F2) has no menu that we saw: it went straight to sending the file to the PC. See [backup.md](backup.md) and, for the bytes, [protocol.md](protocol.md#backup).
- Restore, Boards, Pass-Thru, Password and Monitor were not walked.

## Maintenance

Only the way to the inventory has been walked.

| Menu | Items |
|---|---|
| Maintenance | System (F1), Slot (F2), Port (F3), Exit (F5) |
| Maintenance, System | Status (F1), Error Log (F2), Inventory (F3), Access Log (F4), Upgrd/Instll (F6), MW LP Update (F7), Exit (F5) |

Inventory opens on the processor, whose screen shows the release and version, such as `LEGEND 6.1 V11.1`. Upgrd/Instll is next to it: leave it alone.

## System Programming

| Key | Item | Key | Item |
|---|---|---|---|
| F1 | System | F6 | Extensions |
| F2 | SysRenumber | F7 | Options |
| F3 | Operator | F8 | Tables |
| F4 | LinesTrunks | F9 | AuxEquip |
| F5 | Exit | F10 | NightSrvce |

Second page: Labeling, Data, Print, Cntr-Prg (F1 to F4), Language (F6), Exit (F5).

**Print**, on the second page (F3), has three pages of reports; they are listed in [reports.md](reports.md#every-report-on-the-print-menu).

## One level down

Items are listed left column first (F1 to F4), then right (F6 to F10). A column marked † has fewer items than keys, and where its blanks fall was not recorded, so its keys are not certain here. [menu-tree.md](menu-tree.md) has them as the guide prints them.

| Menu | Page | Left | Right |
|---|---|---|---|
| Extensions | 1 | LinesTrunks, Line Copy, Dial OutCd, Restriction | RestrctCopy, Account, BIS/HFAI, Call PickUp, VoiceSignl |
| | 2 | Ext Status, Group Page, Group Cover, Grp Calling | ARS Restrct, Mic Disable, Remote Frwd, Auth Code, Delay Frwd |
| | 3 | TrkTransfer, Cover Delay, HotLine, DisplayPref | ServiceObs † |
| Options | 1 | Transfer, CampOn, CallParkRtn † | Callback, Ext Status, SMDR, InsideDial, ReminderSrv |
| | 2 | Unassigned, BehndSwitch, RecallTimer, Rotary | Inter-digit, Ringing Freq, SecDT Timer † |
| Tables | | AllowList, AllowTo, Disallow, DisallowTo | ARS, UDP Routing † |
| AuxEquip | | MusicOnHold, Ldspkr Pg, Fax, MaintAlarms | VMS/AA, CTI Link † |
| NightSrvce | | GroupAssign, OutRestrict, Emergency, ExcludeList | Start, Stop, Time Control, Cover Contrl † |
| Operator | | Positions, Queued Call, Hold Timer, DLC Hold | |
| LinesTrunks | 1 | LS/GS/DS1, TIE Lines, TT/LS Disc, DID | PRI, Copy, RemoteAccss, Pools, Toll Type |
| | 2 | HoldDiscnct, PrncipalUsr, QCC Prior, QCC Oper | LS-ID Delay, ClockSync, BRI, T1 Data NW, UDP |

## Other screens in the recordings

WinSPM's own reading of data also passes through these: the SysProg/Maint access log, System Inventory, Extension, Line, Group Calling, Pool, Adjunct, Page Group, Park and Listed Directory numbers, the System menu (Restart, MaintenBusy, SProg Port, Date, Mode, Time, Board Renum, Back/Restore) and the Print reports menu.

## Not walked yet

What has not been seen on the system. The third column is what [menu-tree.md](menu-tree.md) has for it from the manuals.

| Where | Not seen live | From the manuals |
|---|---|---|
| Main menu | Inside Restore, Boards, Pass-Thru and Password | What each does |
| Main menu | Inside Monitor | Nothing |
| Maintenance | Slot and Port; under System, Status, Error Log and the rest of Inventory | The menus, from the 1991 manual for the first release |
| Maintenance, System | Access Log, Upgrd/Instll and MW LP Update | Nothing |
| System Programming, System | The keys and layout of its items (named under [Other screens](#other-screens-in-the-recordings)), and what each opens | All |
| System Programming | Inside SysRenumber, Labeling, Data, Cntr-Prg and Language | All |
| One level down | What each item in that table opens | The menus; the guide's procedures have the prompts and values |
| Print | What Trunk Info and Ext Info ask before printing | Both |

Check these on the system first, because the guide and our recordings differ:

- **Options, page 1:** the guide has Delay Ring at F4.
- **Options, page 2:** the guide has Cover Delay at F6, with Inter-Digit, Ringing Freq and SecDT Timer below it.

Some items change or interrupt the system. See [the list](menu-tree.md#do-not-open-these-to-explore) before opening anything new.
