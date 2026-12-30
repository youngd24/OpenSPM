# Menu tree

Where every menu leads, put together from the manuals and from what was seen on a system. For only what was seen live, with its bytes and keys, see [menus.md](menus.md).

## Sources

| Mark | Source |
|---|---|
| **live** | Seen on a Merlin Legend, release 6.1 V11.1, Hybrid/PBX |
| **guide** | *Release 6.1 System Programming*, 555-661-111, August 1998. Page numbers are its own |
| **1991** | *Installation, Programming, & Maintenance*, 555-610-140, August 1991, for the first release. Menus may have changed since |

Each heading gives the source of what is under it. An item from elsewhere carries its own mark.

## Reading it

- Items are in key order. The key follows the name where the guide prints the screen; keys on guide items were worked out from an item's place on the printed screen, not pressed. No key means the screen was not checked.
- Exit is F5 on every menu, and is left out. On screens that take a value, the guide shows Enter at F10 and, where there is one, Next at F9.
- "Page 2" is reached with More.
- Where a menu item asks for something first, such as a slot or extension number, that is noted only where it matters to the path. The step-by-step procedures in the guide have every prompt and value.
- Find an item by its word on the screen, not by its key. Spelling varies a little, even within the guide.

## Main menu (live)

- **Sys Program** (F1): "System Set-up: Review and Exit", then Exit (F5) to [System Programming](#system-programming-live)
- **Backup** (F2): sends the programming to the PC; see [backup.md](backup.md)
- **Boards** (F3): a two-page list of module types to assign to the next free slot (guide 2-31)
- **Print Opts** (F4): SMDR Port (F1), PC Port (F2)
- **Monitor** (F5): not described; the guide keeps it for the support organization
- **Maintenance** (F6): see [Maintenance](#maintenance)
- **Restore** (F7): loads a backup file from the PC (guide 2-48)
- **Pass-Thru** (F8): remote connection through the system to an IS II/III PC (guide 2-43)
- **Password** (F9): asks for the old password, the new one, and the new one again (guide 2-46)
- **Language** (F10): English (F1), French (F2), Spanish (F3), for the console display only

## System Programming (live)

- Page 1: System (F1), SysRenumber (F2), Operator (F3), LinesTrunks (F4), Extensions (F6), Options (F7), Tables (F8), AuxEquip (F9), NightSrvce (F10)
- Page 2: Labeling (F1), Data (F2), Print (F3), Cntr-Prg (F4), Language (F6)

The guide's list of the whole hierarchy is on pages 1-24 to 1-43.

## System (guide 3-2)

- **Restart** (F1): Yes or No. A cold start: calls drop, programming is kept (see [backup.md](backup.md#cold-start-and-frigid-start))
- **SProg Port** (F2): extension number. Ends the session
- **Mode** (F3): Key, Hybrid/PBX, BehindSwitch
- **Board Renum** (F4)
- **MaintenBusy** (F6)
  - Enable (F1), then Auto Busy TIE Trunks: Enable (F1), Disable (F2)
  - Disable (F2)
- **Date** (F7)
- **Time** (F8)
- **Back/Restore** (F9), headed "Memory Card" (guide 3-624)
  - Backup (F1): BACK1 (F1), BACK2 (F2), BACK3 (F3), AUTO.BACK1 (F6), AUTO.BACK2 (F7). The first three can be renamed and come with the month and day
  - Auto Backup (F2): Off (F1), Daily (F2), Weekly (F3)
  - Restore (F6): the same five names

## SysRenumber (guide 3-20)

- **Default Numbering** (F1): 2-Digit (F1), 3-Digit (F2), SetUp Space (F3)
- **Single** (F2)
  - Page 1: Lines (F1), Extensions (F2), Pools (F3), Group Page (F4), GrpCalling (F6), Adjuncts (F7), Park (F8), ARS DialOut (F9), RemoteAccs (F10)
  - Page 2: DSS Buttons (F1), ListDirctNo (F2)
- **Block** (F3): Lines (F1), Extensions (F2), Adjuncts (F3)
- **NonLocal UDP** (F4): extension ranges on other systems in the network

## Operator (guide 3-42 and 3-364)

- **Positions** (F1, live): Direct Line (F1), Queued Call (F2). Saving changed positions restarts the system
- **Queued Call** (F2, live)
  - Page 1
    - Hold Rtrn (F1): Return to Queue (F1), Remain on Hold (F2)
    - HoldRelease (F2): Auto Hold (F1), Auto Release (F2)
    - Threshold (F3)
    - ElvatePrior (F4)
    - InQue Alert (F6): InQue Alert Enable (F1), InQue Alert Disable (F2)
    - Call Types (F7): Dial 0 (F1), Follow/Frwd (F2), UnassignDID (F3), ListedNumbr (F4), QCC Ext (F6), Returning (F7), GrpCoverage (F8). Most then offer Priority (F1) and Operator (F2)
    - Msg Center (F8)
    - ExtndComplt (F9): Automatic Complete (F1), Manual Complete (F2)
    - Return Ring (F10)
  - Page 2
    - QCC Backup (F1)
    - Voice Annc (F2): Enabled (F1), Disabled (F2)
- **Hold Timer** (F3, live)
- **DLC Hold** (F4, live): Auto Hold Enable (F1), Auto Hold Disable (F2)

## LinesTrunks (guide 3-48)

The items on both pages were seen live; what they open is from the guide.

### Page 1

- **LS/GS/DS1** (F1): asks for a slot; what follows depends on the module there
  - GS/LS modules: GroundStart (F1), Loop Start (F2), All Ground (F6), All Loop (F7)
  - DS1 module (guide 3-105)
    - Type (F1)
      - T1 (F1)
        - Page 1: GroundStart (F1), Loop Start (F2), TIE (F3), Unequipped (F4), All Ground (F6), All Loop (F7), All TIE (F8), All Unequip (F9)
        - Page 2: DID (F1), S56 Data (F2), All DID (F6), All S56Data (F7)
        - TIE and All TIE: TIE-PBX (F1), Toll (F2), S56 Data (F3)
        - S56 Data and All S56Data: Direction (F1), Intype (F2), Outtype (F3), AnsSupvr (F4), Disconnect (F6), Inmode (F7), Outmode (F8)
      - PRI (F2)
    - FrameFormat (F2): D4 Compatible (F1), Extended Super Frame (F2)
    - Suppression (F3): AMI-ZCS (F1), B8ZS (F2)
    - Signaling (F4): Robbed Bit (F1), Common Channel (F2)
    - Line Comp (F6)
    - ChannelUnit (F7): Foreign Exchange (F1), Special Access (F2)
- **TIE Lines** (F2) (guide 3-139)
  - Direction (F1): Two Way, OutGoing, Incoming
  - Intype (F2) and Outtype (F3): Wink, Delay, Immed, Auto
  - E&M Signal (F4): Type 1S, Type 1C, Type 5
  - Inmode (F6), Outmode (F7), Dialtone (F8), AnsSupvr (F9), Disconnect (F10)
- **TT/LS Disc** (F3): Outmode (F1); LS Disconnect (F2): Yes (F1), No (F2)
- **DID** (F4) (guide 3-161)
  - Block (F1)
  - Type (F2): Immed, Wink
  - Disconnect (F3), ExpectDigit (F4), DeleteDigit (F6), Add Digits (F7)
  - Signaling (F8): Rotary (F1), Touch Tone (F2)
  - InvalDstn (F9): Send to Backup Extension (F1), Return Fast Busy (F2)
- **PRI** (F6): see [PRI](#pri-guide-3-183)
- **Copy** (F7): Single (F1), Block (F2)
- **RemoteAccss** (F8) (guide 3-502)
  - LinesTrunks (F1): Dedicated (F1), Shared (F2), No Remote (F3)
  - Non-TIE (F2) and TIE Lines (F3), each with
    - BarrierCode (F1): Barrier Code Required (F1), Barrier Code Not Required (F2)
    - Restriction (F2): Unrestricted (F1), Outward Restrict (F2), Toll Restrict (F3)
    - ARS Restrct (F3), Allow List (F4), DisallowLst (F6)
  - BarrierCode (F4)
    - SProg/Maint (F1): not available in this release, by the guide
    - Code Info (F2): Code Length (F1), Code Entry (F2)
    - Restriction (F3): Unrestricted (F1), Outward Restrict (F2), Toll Restrict (F3)
    - ARS Restrct (F4), Allow List (F6), DisallowLst (F7)
  - AutoQueuing (F6): Enable (F1), Disable (F2)
- **Pools** (F9)
- **Toll Type** (F10)

### Page 2

- **HoldDiscnct** (F1), **PrncipalUsr** (F2), **QCC Prior** (F3), **QCC Oper** (F4), **LS-ID Delay** (F6)
- **ClockSync** (F7): Primary (F1), Secondary (F2), Tertiary (F3), each Loop (F1) or Local (F2)
- **BRI** (F8) (guide 3-261)
  - SPID/DN (F1)
  - Timers (F2): T200 (F1), T203 (F2), T303 (F3), T305 (F4), T308 (F6)
- **T1 Data NW** (F9): S56 Dial Plan Routing (F1)
- **UDP** (F10): SwNum-Single (F1), SwNum-Block (F2)

### PRI (guide 3-183)

- **PhoneNumber** (F1)
- **B-ChannlGrp** (F2)
  - B Channels (F1)
  - Lines (F2)
  - NetworkServ (F3): the [services](#pri-services) below
  - Copy Number (F4): Copy PhnNum to NumToSend (F1), Do not Copy Phone Number (F2)
  - IncomingRtg (F6): Routing by Dial Plan (F1), Route by Line Appearance (F2), Route Directly to UDP (F3)
- **NumbrToSend** (F3): Extension Only, Base Number with Ext., Line Telephone Number
- **Test TelNum** (F4)
- **Protocol** (F6)
  - Timers (F1)
    - Page 1: T200 Timer (F1), T203 Timer (F2), N200 Counter (F3), N201 Counter (F4), K Counter (F6), T303 Timer (F7), T305 Timer (F8), T308 Timer (F9), T309 Timer (F10)
    - Page 2: T310 Timer (F1), T313 Timer (F2), T316 Timer (F3)
  - TEI (F2)
- **DialPlanRtg** (F7)
  - Service (F1): the [services](#pri-services) below
  - Patterns (F2), TotalDigits (F3), DeleteDigit (F4), Add Digits (F6)
- **OutgoingTbl** (F8)
  - NetwkSelect (F1)
  - SpecialServ (F2)
    - Pattern (F1)
    - Operator (F2): Local Operator (F1), Presubscribed Carrier (F2), No Operator (F3)
    - TypeOfNumber (F3): National (F1), International (F2)
    - DeleteDigit (F4)
  - CBC Service (F3)
    - Patterns (F1)
    - Voice/Data (F2): Voice Only (F1), Data Only (F2), Voice/Data (F3)
    - NetworkServ (F3): the [services](#pri-services) below
    - DeleteDigit (F4)
- **SwitchType** (F9): 4ESS, 5ESS, DMS-250, DMS-100, DEX600E, Legend-Ntwk, Legend-PBX

#### PRI services

Three menus choose from these, with small differences.

| Group | Services | Offered by |
|---|---|---|
| AT&T Toll | MegacomWATS, ACCUNET SDS, SoftDefNetw, Megacom 800, MULTIQUEST, LongDistnce | All three; CBC Service has no Megacom 800 or MULTIQUEST |
| 5ESS Local | OUTWATS, 56/64 Digtl, VirtPrivNet, INWATS | All three; CBC Service has no INWATS |
| MCI Toll | MCI PRISM, MCI VNET, MCI 800, MCI 900 | All three; CBC Service has only PRISM and VNET |
| DMS-100 Local | DMS-Private, DMS-INWATS, DMS-OUTWATS, DMS-FX, DMS-TieTrk | All three; CBC Service has no DMS-INWATS |
| Misc | Other, with CallByCall (NetworkServ), Any Service and No Service (DialPlanRtg), or No Service (CBC Service) | All three |
| Legend UDP | ElectTandNwk | NetworkServ only |

## Extensions (guide 3-268 and 3-312)

The items on all three pages were seen live; what they open is from the guide.

### Page 1

- **LinesTrunks** (F1)
- **Line Copy** (F2): Single (F1), Block (F2)
- **Dial OutCd** (F3)
- **Restriction** (F4): Unrestricted (F1), Outward Restrict (F2), Toll Restrict (F3)
- **RestrctCopy** (F6): Single (F1), Block (F2)
- **Account** (F7), **BIS/HFAI** (F8), **Call PickUp** (F9), **VoiceSignl** (F10)

### Page 2

- **Ext Status** (F1), **Group Page** (F2), **Group Cover** (F3)
- **Grp Calling** (F4) (guide 3-408 and 3-414)
  - Page 1
    - Hunt Type (F1): Circular (F1), Linear (F2), Most Idle (F3)
    - DelayAnnce (F2): Primary Announcements (F1), Secondary Announcement (F2), Announcement Interval (F3), Repeat Announcement (F4)
    - GrpCoverage (F3)
    - Message (F4)
    - Queue Alarm (F6): Alarm Threshold 1 (F1), 2 (F2), 3 (F3)
    - Xtnl Alert (F7)
    - Overflow (F8): Number Based (F1), Time Based (F2), Prompt Based (F3)
    - Members (F9)
    - Line/Pool (F10)
  - Page 2
    - Group Type (F1): Auto Login, Auto Logout, Integ VMI, Generic VMI
    - Queue Ctrl (F2)
- **ARS Restrct** (F6), **Mic Disable** (F7), **Remote Frwd** (F8), **Auth Code** (F9), **Delay Frwd** (F10)

### Page 3

- **TrkTransfer** (F1)
- **Cover Delay** (F2): Primary (F1), Secondary (F2), Group Cover (F3)
- **HotLine** (F3)
- **DisplayPref** (F4): Calling Name, Calling Num, Both
- **ServiceObs** (F6): Observer (F1); Warning (F2): Yes, No; Members (F3)

## Options (guide 1-37)

The items were seen live, except the two marked guide. Those two are not in our recordings: either we missed them or this system does not show them.

### Page 1

- **Transfer** (F1)
  - Return Time (F1)
  - One Touch (F2): Transfer (F1), then Manual (F1) or Automatic (F2); Hold (F2)
  - Audible (F3): Music On Hold (F1), Ringback (F2)
  - Type (F4): Voice Announce (F1), Ring (F2)
- **CampOn** (F2), **CallParkRtn** (F3)
- **Delay Ring** (F4, guide)
- **Callback** (F6)
- **Ext Status** (F7): Hotel (F1), GrpCall/CMS (F2)
- **SMDR** (F8)
  - Format (F1): Basic SMDR (F1), ISDN SMDR (F2)
  - Call Length (F2)
  - Call Report (F3): In/Out (F1), Out Only (F2)
  - New Page (F4)
  - Auth Code (F6)
  - Talk Time (F7): Enable (F1), Disable (F2)
  - UDP (F8): Log Incoming/Outgoing (F1), Log None (F2)
- **InsideDial** (F9): Inside, Outside
- **ReminderSrv** (F10)

### Page 2

- **Unassigned** (F1): QCC Queue (F1), Extension (F2), Grp Calling (F3)
- **BehndSwitch** (F2): Transfer (F1), Conference (F2), Drop (F3)
- **RecallTimer** (F3): 350 ms (F1), 450 ms (F2), 650 ms (F3), 1 sec (F4)
- **Rotary** (F4): Delay (F1), No Delay (F2)
- **Cover Delay** (F6, guide)
- **Inter-Digit** (F7)
- **Ringing Freq** (F8): asks for a slot; 20Hz (F1), 25Hz (F2)
- **SecDT Timer** (F9)

If Cover Delay is not on the screen, the three below it may sit one key higher.

## Tables (guide 3-492)

The items were seen live; what they open is from the guide.

- **AllowList** (F1), **AllowTo** (F2), **Disallow** (F3), **DisallowTo** (F4)
- **ARS** (F6)
  - Page 1
    - ARS 1+7Dial (F1): Within Area Code (F1), Not within Area Code (F2)
    - ARS Input (F2): 6-Digit (F1), Area Code (F2), Exchange (F3), 1+7 (F4)
    - Sub A Pools (F3), Sub A FRL (F4), SubA Absorb (F6), Sub A Digit (F7), Sub B Start (F8), Sub B Stop (F9), Sub B Pool (F10)
  - Page 2
    - Sub B FRL (F1), SubB Absorb (F2), Sub B Digit (F3)
    - SpeclNumber (F4): ARS FRL (F1), ARS Digit (F2)
    - Dial 0 (F6): ARS Pool (F1), ARS FRL (F2), ARS Digits (F3)
    - Sub A Data (F7) and Sub B Data (F8): Voice Only (F1), Data Only (F2), Voice/Data (F3)
- **UDP Routing** (F7): asks for a pattern and a route
  - Pool (F1), FRL (F2), Absorb (F3), Digits (F4)
  - Data (F6): Voice Only (F1), Data Only (F2), Voice/Data (F3)

## AuxEquip (guide 3-291)

The items were seen live; what they open is from the guide.

- **MusicOnHold** (F1), **Ldspkr Pg** (F2)
- **Fax** (F3): Extension (F1), Msg Waiting (F2), Threshold (F3)
- **MaintAlarms** (F4)
- **VMS/AA** (F6): TransferRtn (F1), TT Duration (F2), TT Interval (F3)
- **CTI Link** (F7)

## NightSrvce (guide 3-582)

The items were seen live; what they open is from the guide.

- **GroupAssign** (F1): Extensions (F1), Calling Grp (F2), Lines (F3)
- **OutRestrict** (F2), **Emergency** (F3), **ExcludeList** (F4), **Start** (F6), **Stop** (F7)
- **Time Control** (F8): On (F1), Off (F2)
- **Cover Control** (F9): Enable (F1), Disable (F2)

## Labeling (guide 3-596)

- **Directory** (F1): System (F1), Extension (F2), Personal (F3)
- **LinesTrunks** (F2), **PostMessage** (F3), **Grp Calling** (F4)

## Data (guide 3-619)

- **Voice/Data** (F1), **2B Data**

## Print (live)

The 27 choices are in [reports.md](reports.md#every-report-on-the-print-menu). Two ask a question first (guide 3-617):

- **Trunk Info**: TIE (F1), DID (F2), Loop/Ground (F3), General (F4), S56 Data (F6)
- **Ext Info**: an extension number

## Cntr-Prg (guide 4-1)

- **Program Ext** (F1), **Copy Ext** (F2)

## Language (guide 3-6)

- **SystemLang** (F1): English (F1), French (F2), Spanish (F3)
- **Extensions** (F2): Single (F1), Block (F2), each English (F1), French (F2), Spanish (F3)
- **SMDR** (F3) and **Printer** (F4): English (F1), French (F2), Spanish (F3)

## Maintenance

The first level and the items under System were seen live. The rest is from the 1991 manual, so expect differences; no keys are given for it.

- **System** (F1, live)
  - Status (F1, live): the lights on each module, a few slots to a page (1991)
  - Error Log (F2, live): Last 10, Permanent, Transient, and the most recent alarm (1991)
  - Inventory (F3, live): the processor, then one module per page (first screen live, the rest 1991)
  - Access Log (F4, live): not described
  - Upgrd/Instll (F6, live): not described
  - MW LP Update (F7, live): not described
- **Slot** (F2, live): asks for a slot number, 00 to 17 (1991)
  - Slot 00, the processor: Status, Auto Test, Demand Test
    - Demand Test: Peek, Poke, System Erase. The Release 6.1 installation manual (555-661-140, page 7-2) gives this same path to System Erase, so it is there on 6.1
  - Any other slot: Status, Busy-Out, Restore, Demand Test, Reset
    - Demand Test: Go, Repeat
  - A 100D module adds CSU-lpbk, Clock, and Error Events (Current hr, Previous hr)
- **Port** (F3, live) (1991)
  - Line/Trunk and Station: ask for a number, then Status, Busy Out, Restore
  - RS232 Port1, RS232 Port2 and Modem: Reset

## Do not open these to explore

They change or interrupt the system, by the manuals or by their names. Some ask first; do not count on it.

- **Main menu:** Restore
- **System:** Restart, SProg Port, Mode, Board Renum, MaintenBusy, and Restore under Back/Restore
- **SysRenumber:** all of it
- **Operator:** Positions
- **Maintenance:** Upgrd/Instll; under Slot, Busy-Out, Reset, Restore and Demand Test, where System Erase wipes the system's memory; under Port, Busy Out, Restore and Reset

## Map of every menu

The same tree as paths, one line for each menu, without keys or sources. `->` leads to the next menu, `|` separates the choices on one menu, and `[!]` marks what not to open to explore. Choices with menus of their own have their own lines below.

### Main menu and Maintenance

```
Main -> Sys Program | Backup | Boards | Print Opts | Monitor | Maintenance | Restore [!] | Pass-Thru | Password | Language
Main -> Sys Program -> Exit -> System Programming
Main -> Print Opts -> SMDR Port | PC Port
Main -> Language -> English | French | Spanish

Maintenance -> System | Slot | Port
Maintenance -> System -> Status | Error Log | Inventory | Access Log | Upgrd/Instll [!] | MW LP Update
Maintenance -> System -> Error Log -> Last 10 | Permanent | Transient
Maintenance -> Slot -> 00 -> Status | Auto Test | Demand Test [!]
Maintenance -> Slot -> 00 -> Demand Test [!] -> Peek | Poke | System Erase
Maintenance -> Slot -> 01 to 17 -> Status | Busy-Out [!] | Restore [!] | Demand Test [!] | Reset [!]
Maintenance -> Slot -> 01 to 17 -> Demand Test [!] -> Go | Repeat
Maintenance -> Slot -> 100D module -> as 01 to 17, and CSU-lpbk | Clock | Error Events
Maintenance -> Slot -> 100D module -> Error Events -> Current hr | Previous hr
Maintenance -> Port -> Line/Trunk | Station | RS232 Port1 | RS232 Port2 | Modem
Maintenance -> Port -> Line/Trunk -> Status | Busy Out [!] | Restore [!]
Maintenance -> Port -> Station -> Status | Busy Out [!] | Restore [!]
Maintenance -> Port -> RS232 Port1 -> Reset [!]
Maintenance -> Port -> RS232 Port2 -> Reset [!]
Maintenance -> Port -> Modem -> Reset [!]
```

### System Programming

```
System Programming -> System | SysRenumber [!] | Operator | LinesTrunks | Extensions | Options | Tables | AuxEquip | NightSrvce
System Programming -> More -> Labeling | Data | Print | Cntr-Prg | Language
```

The maps below start from one of these.

### System, SysRenumber and Operator

```
System -> Restart [!] | SProg Port [!] | Mode [!] | Board Renum [!] | MaintenBusy [!] | Date | Time | Back/Restore
System -> Restart [!] -> Yes | No
System -> Mode [!] -> Key | Hybrid/PBX | BehindSwitch
System -> MaintenBusy [!] -> Enable | Disable
System -> MaintenBusy [!] -> Enable -> Auto Busy TIE Trunks -> Enable | Disable
System -> Back/Restore -> Backup | Auto Backup | Restore [!]
System -> Back/Restore -> Backup -> BACK1 | BACK2 | BACK3 | AUTO.BACK1 | AUTO.BACK2
System -> Back/Restore -> Auto Backup -> Off | Daily | Weekly
System -> Back/Restore -> Restore [!] -> BACK1 | BACK2 | BACK3 | AUTO.BACK1 | AUTO.BACK2

SysRenumber [!] -> Default Numbering | Single | Block | NonLocal UDP
SysRenumber [!] -> Default Numbering -> 2-Digit | 3-Digit | SetUp Space
SysRenumber [!] -> Single -> Lines | Extensions | Pools | Group Page | GrpCalling | Adjuncts | Park | ARS DialOut | RemoteAccs
SysRenumber [!] -> Single -> More -> DSS Buttons | ListDirctNo
SysRenumber [!] -> Block -> Lines | Extensions | Adjuncts

Operator -> Positions [!] | Queued Call | Hold Timer | DLC Hold
Operator -> Positions [!] -> Direct Line | Queued Call
Operator -> Queued Call -> Hold Rtrn | HoldRelease | Threshold | ElvatePrior | InQue Alert | Call Types | Msg Center | ExtndComplt | Return Ring
Operator -> Queued Call -> More -> QCC Backup | Voice Annc
Operator -> Queued Call -> Hold Rtrn -> Return to Queue | Remain on Hold
Operator -> Queued Call -> HoldRelease -> Auto Hold | Auto Release
Operator -> Queued Call -> InQue Alert -> InQue Alert Enable | InQue Alert Disable
Operator -> Queued Call -> Call Types -> Dial 0 | Follow/Frwd | UnassignDID | ListedNumbr | QCC Ext | Returning | GrpCoverage
Operator -> Queued Call -> Call Types -> most of these -> Priority | Operator
Operator -> Queued Call -> ExtndComplt -> Automatic Complete | Manual Complete
Operator -> Queued Call -> More -> Voice Annc -> Enabled | Disabled
Operator -> DLC Hold -> Auto Hold Enable | Auto Hold Disable
```

### LinesTrunks

```
LinesTrunks -> LS/GS/DS1 | TIE Lines | TT/LS Disc | DID | PRI | Copy | RemoteAccss | Pools | Toll Type
LinesTrunks -> More -> HoldDiscnct | PrncipalUsr | QCC Prior | QCC Oper | LS-ID Delay | ClockSync | BRI | T1 Data NW | UDP

LinesTrunks -> LS/GS/DS1 -> GS/LS module -> GroundStart | Loop Start | All Ground | All Loop
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Type | FrameFormat | Suppression | Signaling | Line Comp | ChannelUnit
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Type -> T1 | PRI
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Type -> T1 -> GroundStart | Loop Start | TIE | Unequipped | All Ground | All Loop | All TIE | All Unequip
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Type -> T1 -> More -> DID | S56 Data | All DID | All S56Data
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Type -> T1 -> TIE or All TIE -> TIE-PBX | Toll | S56 Data
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Type -> T1 -> More -> S56 Data or All S56Data -> Direction | Intype | Outtype | AnsSupvr | Disconnect | Inmode | Outmode
LinesTrunks -> LS/GS/DS1 -> DS1 module -> FrameFormat -> D4 Compatible | Extended Super Frame
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Suppression -> AMI-ZCS | B8ZS
LinesTrunks -> LS/GS/DS1 -> DS1 module -> Signaling -> Robbed Bit | Common Channel
LinesTrunks -> LS/GS/DS1 -> DS1 module -> ChannelUnit -> Foreign Exchange | Special Access

LinesTrunks -> TIE Lines -> Direction | Intype | Outtype | E&M Signal | Inmode | Outmode | Dialtone | AnsSupvr | Disconnect
LinesTrunks -> TIE Lines -> Direction -> Two Way | OutGoing | Incoming
LinesTrunks -> TIE Lines -> Intype -> Wink | Delay | Immed | Auto
LinesTrunks -> TIE Lines -> Outtype -> Wink | Delay | Immed | Auto
LinesTrunks -> TIE Lines -> E&M Signal -> Type 1S | Type 1C | Type 5

LinesTrunks -> TT/LS Disc -> Outmode | LS Disconnect
LinesTrunks -> TT/LS Disc -> LS Disconnect -> Yes | No

LinesTrunks -> DID -> Block | Type | Disconnect | ExpectDigit | DeleteDigit | Add Digits | Signaling | InvalDstn
LinesTrunks -> DID -> Type -> Immed | Wink
LinesTrunks -> DID -> Signaling -> Rotary | Touch Tone
LinesTrunks -> DID -> InvalDstn -> Send to Backup Extension | Return Fast Busy

LinesTrunks -> Copy -> Single | Block

LinesTrunks -> RemoteAccss -> LinesTrunks | Non-TIE | TIE Lines | BarrierCode | AutoQueuing
LinesTrunks -> RemoteAccss -> LinesTrunks -> Dedicated | Shared | No Remote
LinesTrunks -> RemoteAccss -> Non-TIE or TIE Lines -> BarrierCode | Restriction | ARS Restrct | Allow List | DisallowLst
LinesTrunks -> RemoteAccss -> Non-TIE or TIE Lines -> BarrierCode -> Barrier Code Required | Barrier Code Not Required
LinesTrunks -> RemoteAccss -> Non-TIE or TIE Lines -> Restriction -> Unrestricted | Outward Restrict | Toll Restrict
LinesTrunks -> RemoteAccss -> BarrierCode -> SProg/Maint | Code Info | Restriction | ARS Restrct | Allow List | DisallowLst
LinesTrunks -> RemoteAccss -> BarrierCode -> Code Info -> Code Length | Code Entry
LinesTrunks -> RemoteAccss -> BarrierCode -> Restriction -> Unrestricted | Outward Restrict | Toll Restrict
LinesTrunks -> RemoteAccss -> AutoQueuing -> Enable | Disable

LinesTrunks -> More -> ClockSync -> Primary | Secondary | Tertiary
LinesTrunks -> More -> ClockSync -> Primary, Secondary or Tertiary -> Loop | Local
LinesTrunks -> More -> BRI -> SPID/DN | Timers
LinesTrunks -> More -> BRI -> Timers -> T200 | T203 | T303 | T305 | T308
LinesTrunks -> More -> T1 Data NW -> S56 Dial Plan Routing
LinesTrunks -> More -> UDP -> SwNum-Single | SwNum-Block
```

### LinesTrunks, PRI

These start from LinesTrunks.

```
PRI -> PhoneNumber | B-ChannlGrp | NumbrToSend | Test TelNum | Protocol | DialPlanRtg | OutgoingTbl | SwitchType

PRI -> B-ChannlGrp -> B Channels | Lines | NetworkServ | Copy Number | IncomingRtg
PRI -> B-ChannlGrp -> NetworkServ -> AT&T Toll | 5ESS Local | MCI Toll | Misc | DMS-100 Local | Legend UDP
PRI -> B-ChannlGrp -> NetworkServ -> AT&T Toll -> MegacomWATS | ACCUNET SDS | SoftDefNetw | Megacom 800 | MULTIQUEST | LongDistnce
PRI -> B-ChannlGrp -> NetworkServ -> 5ESS Local -> OUTWATS | 56/64 Digtl | VirtPrivNet | INWATS
PRI -> B-ChannlGrp -> NetworkServ -> MCI Toll -> MCI PRISM | MCI VNET | MCI 800 | MCI 900
PRI -> B-ChannlGrp -> NetworkServ -> Misc -> Other | CallByCall
PRI -> B-ChannlGrp -> NetworkServ -> DMS-100 Local -> DMS-Private | DMS-INWATS | DMS-OUTWATS | DMS-FX | DMS-TieTrk
PRI -> B-ChannlGrp -> NetworkServ -> Legend UDP -> ElectTandNwk
PRI -> B-ChannlGrp -> Copy Number -> Copy PhnNum to NumToSend | Do not Copy Phone Number
PRI -> B-ChannlGrp -> IncomingRtg -> Routing by Dial Plan | Route by Line Appearance | Route Directly to UDP

PRI -> NumbrToSend -> Extension Only | Base Number with Ext. | Line Telephone Number

PRI -> Protocol -> Timers | TEI
PRI -> Protocol -> Timers -> T200 Timer | T203 Timer | N200 Counter | N201 Counter | K Counter | T303 Timer | T305 Timer | T308 Timer | T309 Timer
PRI -> Protocol -> Timers -> More -> T310 Timer | T313 Timer | T316 Timer

PRI -> DialPlanRtg -> Service | Patterns | TotalDigits | DeleteDigit | Add Digits
PRI -> DialPlanRtg -> Service -> AT&T Toll | 5ESS Local | MCI Toll | Misc | DMS-100 Local
PRI -> DialPlanRtg -> Service -> AT&T Toll -> MegacomWATS | ACCUNET SDS | SoftDefNetw | Megacom 800 | MULTIQUEST | LongDistnce
PRI -> DialPlanRtg -> Service -> 5ESS Local -> OUTWATS | 56/64 Digtl | VirtPrivNet | INWATS
PRI -> DialPlanRtg -> Service -> MCI Toll -> MCI PRISM | MCI VNET | MCI 800 | MCI 900
PRI -> DialPlanRtg -> Service -> Misc -> Other | Any Service | No Service
PRI -> DialPlanRtg -> Service -> DMS-100 Local -> DMS-Private | DMS-INWATS | DMS-OUTWATS | DMS-FX | DMS-TieTrk

PRI -> OutgoingTbl -> NetwkSelect | SpecialServ | CBC Service
PRI -> OutgoingTbl -> SpecialServ -> Pattern | Operator | TypeOfNumber | DeleteDigit
PRI -> OutgoingTbl -> SpecialServ -> Operator -> Local Operator | Presubscribed Carrier | No Operator
PRI -> OutgoingTbl -> SpecialServ -> TypeOfNumber -> National | International
PRI -> OutgoingTbl -> CBC Service -> Patterns | Voice/Data | NetworkServ | DeleteDigit
PRI -> OutgoingTbl -> CBC Service -> Voice/Data -> Voice Only | Data Only | Voice/Data
PRI -> OutgoingTbl -> CBC Service -> NetworkServ -> AT&T Toll | 5ESS Local | MCI Toll | Misc | DMS-100 Local
PRI -> OutgoingTbl -> CBC Service -> NetworkServ -> AT&T Toll -> MegacomWATS | ACCUNET SDS | SoftDefNetw | LongDistnce
PRI -> OutgoingTbl -> CBC Service -> NetworkServ -> 5ESS Local -> OUTWATS | 56/64 Digtl | VirtPrivNet
PRI -> OutgoingTbl -> CBC Service -> NetworkServ -> MCI Toll -> MCI PRISM | MCI VNET
PRI -> OutgoingTbl -> CBC Service -> NetworkServ -> Misc -> Other | No Service
PRI -> OutgoingTbl -> CBC Service -> NetworkServ -> DMS-100 Local -> DMS-Private | DMS-OUTWATS | DMS-FX | DMS-TieTrk

PRI -> SwitchType -> 4ESS | 5ESS | DMS-250 | DMS-100 | DEX600E | Legend-Ntwk | Legend-PBX
```

### Extensions

Page 2 is one More, page 3 is two.

```
Extensions -> LinesTrunks | Line Copy | Dial OutCd | Restriction | RestrctCopy | Account | BIS/HFAI | Call PickUp | VoiceSignl
Extensions -> More -> Ext Status | Group Page | Group Cover | Grp Calling | ARS Restrct | Mic Disable | Remote Frwd | Auth Code | Delay Frwd
Extensions -> More -> More -> TrkTransfer | Cover Delay | HotLine | DisplayPref | ServiceObs

Extensions -> Line Copy -> Single | Block
Extensions -> Restriction -> Unrestricted | Outward Restrict | Toll Restrict
Extensions -> RestrctCopy -> Single | Block

Extensions -> More -> Grp Calling -> Hunt Type | DelayAnnce | GrpCoverage | Message | Queue Alarm | Xtnl Alert | Overflow | Members | Line/Pool
Extensions -> More -> Grp Calling -> More -> Group Type | Queue Ctrl
Extensions -> More -> Grp Calling -> Hunt Type -> Circular | Linear | Most Idle
Extensions -> More -> Grp Calling -> DelayAnnce -> Primary Announcements | Secondary Announcement | Announcement Interval | Repeat Announcement
Extensions -> More -> Grp Calling -> Queue Alarm -> Alarm Threshold 1 | Alarm Threshold 2 | Alarm Threshold 3
Extensions -> More -> Grp Calling -> Overflow -> Number Based | Time Based | Prompt Based
Extensions -> More -> Grp Calling -> More -> Group Type -> Auto Login | Auto Logout | Integ VMI | Generic VMI

Extensions -> More -> More -> Cover Delay -> Primary | Secondary | Group Cover
Extensions -> More -> More -> DisplayPref -> Calling Name | Calling Num | Both
Extensions -> More -> More -> ServiceObs -> Observer | Warning | Members
Extensions -> More -> More -> ServiceObs -> Warning -> Yes | No
```

### Options

`(?)` marks the two items the guide has and our recordings do not.

```
Options -> Transfer | CampOn | CallParkRtn | Delay Ring (?) | Callback | Ext Status | SMDR | InsideDial | ReminderSrv
Options -> More -> Unassigned | BehndSwitch | RecallTimer | Rotary | Cover Delay (?) | Inter-Digit | Ringing Freq | SecDT Timer

Options -> Transfer -> Return Time | One Touch | Audible | Type
Options -> Transfer -> One Touch -> Transfer | Hold
Options -> Transfer -> One Touch -> Transfer -> Manual | Automatic
Options -> Transfer -> Audible -> Music On Hold | Ringback
Options -> Transfer -> Type -> Voice Announce | Ring
Options -> Ext Status -> Hotel | GrpCall/CMS
Options -> SMDR -> Format | Call Length | Call Report | New Page | Auth Code | Talk Time | UDP
Options -> SMDR -> Format -> Basic SMDR | ISDN SMDR
Options -> SMDR -> Call Report -> In/Out | Out Only
Options -> SMDR -> Talk Time -> Enable | Disable
Options -> SMDR -> UDP -> Log Incoming/Outgoing | Log None
Options -> InsideDial -> Inside | Outside

Options -> More -> Unassigned -> QCC Queue | Extension | Grp Calling
Options -> More -> BehndSwitch -> Transfer | Conference | Drop
Options -> More -> RecallTimer -> 350 ms | 450 ms | 650 ms | 1 sec
Options -> More -> Rotary -> Delay | No Delay
Options -> More -> Ringing Freq -> 20Hz | 25Hz
```

### Tables, AuxEquip and NightSrvce

```
Tables -> AllowList | AllowTo | Disallow | DisallowTo | ARS | UDP Routing
Tables -> ARS -> ARS 1+7Dial | ARS Input | Sub A Pools | Sub A FRL | SubA Absorb | Sub A Digit | Sub B Start | Sub B Stop | Sub B Pool
Tables -> ARS -> More -> Sub B FRL | SubB Absorb | Sub B Digit | SpeclNumber | Dial 0 | Sub A Data | Sub B Data
Tables -> ARS -> ARS 1+7Dial -> Within Area Code | Not within Area Code
Tables -> ARS -> ARS Input -> 6-Digit | Area Code | Exchange | 1+7
Tables -> ARS -> More -> SpeclNumber -> ARS FRL | ARS Digit
Tables -> ARS -> More -> Dial 0 -> ARS Pool | ARS FRL | ARS Digits
Tables -> ARS -> More -> Sub A Data or Sub B Data -> Voice Only | Data Only | Voice/Data
Tables -> UDP Routing -> Pool | FRL | Absorb | Digits | Data
Tables -> UDP Routing -> Data -> Voice Only | Data Only | Voice/Data

AuxEquip -> MusicOnHold | Ldspkr Pg | Fax | MaintAlarms | VMS/AA | CTI Link
AuxEquip -> Fax -> Extension | Msg Waiting | Threshold
AuxEquip -> VMS/AA -> TransferRtn | TT Duration | TT Interval

NightSrvce -> GroupAssign | OutRestrict | Emergency | ExcludeList | Start | Stop | Time Control | Cover Control
NightSrvce -> GroupAssign -> Extensions | Calling Grp | Lines
NightSrvce -> Time Control -> On | Off
NightSrvce -> Cover Control -> Enable | Disable
```

### Labeling, Data, Print, Cntr-Prg and Language

These are on page 2 of System Programming.

```
Labeling -> Directory | LinesTrunks | PostMessage | Grp Calling
Labeling -> Directory -> System | Extension | Personal

Data -> Voice/Data | 2B Data

Print -> All | SysSet-up | Dial Plan | Labels | Trunk Info | T1 Info | PRI Info | RmoteAccess | Oper Info
Print -> More -> AllowList | AllowListTo | DisallowLst | DisallowTo | ARS | Ext Direct | Sys Direct | Group Page | Ext Info
Print -> More -> More -> GrpCoverage | Grp Calling | NightServce | Call Pickup | Error Log | Auth Code | BRI Info | NonLcl UDP | Service Obs
Print -> Trunk Info -> TIE | DID | Loop/Ground | General | S56 Data

Cntr-Prg -> Program Ext | Copy Ext

Language -> SystemLang | Extensions | SMDR | Printer
Language -> SystemLang -> English | French | Spanish
Language -> Extensions -> Single | Block
Language -> Extensions -> Single or Block -> English | French | Spanish
Language -> SMDR -> English | French | Spanish
Language -> Printer -> English | French | Spanish
```
