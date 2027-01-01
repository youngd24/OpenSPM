# What we have learned about the reports

From one Merlin Legend, release 6.1 V11.1. Sizes on your system will differ.

## Every report on the Print menu

As listed on the version tested: Merlin Legend release 6.1 V11.1, Hybrid/PBX. Other releases may differ.

There are 27 choices on three pages: All, and 26 single reports. The names are as the screen shows them.

| Page 1 | Page 2 | Page 3 |
|---|---|---|
| All | AllowList | GrpCoverage |
| SysSet-up | AllowListTo | Grp Calling |
| Dial Plan | DisallowLst | NightServce |
| Labels | DisallowTo | Call Pickup |
| Trunk Info | ARS | Error Log |
| T1 Info | Ext Direct | Auth Code |
| PRI Info | Sys Direct | BRI Info |
| RmoteAccess | Group Page | NonLcl UDP |
| Oper Info | Ext Info | Service Obs |

`openspm.py get-reports --list` reads the names from your system. Trunk Info and Ext Info ask a question first; see [Not handled yet](#not-handled-yet).

## Fetch sections, not All

The Legend produces a report slowly: about 80 to 100 characters a second, though the line could carry about 240. WinSPM gets the same speed, so the limit is the Legend.

All is every section one after another, and Extension Information is most of it. It lists each extension and then its adjunct, about 7,000 characters for the pair. It lists all 200 extensions the system has numbers for, whether or not there is hardware behind them: on ours, 49 of the first 57 entries were UNEQUIPPED. That comes to roughly 1.4 million characters, or more than four hours (estimated: we stopped after half an hour). A small system is likely to take just as long.

Fetching the sections you need costs no more per character, but you skip what you don't need, and a failure costs only that section.

## Sizes

Times are for download only, at about 85 characters a second. Add about 15 seconds per run to log on and reach the Print menu.

| Section, as headed in the report | Characters | Download time |
|---|---|---|
| System Information | 2,800 | half a minute |
| System Dial Plan | 10,500 | 2 minutes |
| Label Information | 1,000 | 10 seconds |
| Trunk Information | 12,800 | 2.5 minutes |
| DS1 Information | 100 | a few seconds |
| PRI Information (none on this system) | 20 | a few seconds |
| Remote Access | 700 | 10 seconds |
| Operator Information | 3,000 | half a minute |
| Allowed Lists, and access to them | 1,900 | 20 seconds |
| Disallowed Lists, and access to them | 2,400 | half a minute |
| Automatic Route Selection | 2,600 | half a minute |
| Extension Directory | 2,600 | half a minute |
| System Directory | 200 | a few seconds |
| Group Paging | 20 | a few seconds |
| Extension Information | about 1,400,000 | 4 hours or more |

The reports on the third page of the Print menu, each fetched on its own and timed. One run for all nine took under five minutes.

| Print menu name | Characters | Time |
|---|---|---|
| GrpCoverage (nothing programmed) | 35 | 7 seconds |
| Grp Calling (nothing programmed) | 41 | 7 seconds |
| Call Pickup (nothing programmed) | 26 | 7 seconds |
| Auth Code | 142 | 8 seconds |
| BRI Info | 332 | 10 seconds |
| NightServce | 1,300 | half a minute |
| Service Obs | 2,300 | 40 seconds |
| NonLcl UDP | 7,400 | 75 seconds |
| Error Log | 10,600 | 75 seconds |

## Which to fetch regularly

A judgement, not a rule. These change when someone programs the system, so comparing them over time shows what changed:

- SysSet-up, Dial Plan, Labels
- T1 Info, PRI Info, Trunk Info
- Ext Direct, Sys Direct
- Grp Calling, GrpCoverage

The Error Log is worth fetching to see whether anything is wrong. Extension Information is worth a run of its own only after changing extensions.

## Secrets

The remote access report carries barrier codes, and there is an authorization code report. Both print in clear text (the system programming guide's samples show barrier codes). Treat every report as private.

## When to print

The guide advises against printing while the system handles more than 100 calls an hour.

## Stopping a report

Sending the Exit button (F5, `f2`) on the "Print in Progress" screen stops it at once. The Legend returns to the Print menu and sends no end-of-report mark. `openspm.py` does this if it is interrupted.

Without Exit, the Legend keeps sending whether or not anything is listening.

## Cleaning up the text

- Sections and pages are separated by a form feed, often followed by a run of NUL bytes, which look like padding for a printer.
- Lines start with a carriage return, most with `A` after it. Neither belongs to the text.
- The text also holds tabs.

## Not handled yet

Trunk Info asks for a trunk type and Ext Info for an extension number before printing (from the programming guide; not tried). `openspm.py` cannot answer either, so it cannot fetch them on their own.
