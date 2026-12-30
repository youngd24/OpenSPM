# What we have learned about backups

From one Merlin Legend, release 6.1 V11.1, and one backup taken with WinSPM. Facts marked "guide" are from the Release 6.1 system programming guide (555-661-111), with its page, and have not been tried. The bytes on the wire are in [protocol.md](protocol.md#backup), and what is planned is in [ROADMAP.md](../ROADMAP.md#1-back-up-to-a-file).

## The file

- It was 72,448 bytes. The programming guide says backups from release 1.1 are compressed, to about 70,000 to 85,000 bytes. This one was that size but not compressed: the posted messages read as plain text in it, and zlib takes it to 2,822 bytes.
- WinSPM saves it as an `.AMS` file. That file was the same size as the data received, and matched it at all of the 46 places compared.
- Treat it as holding passwords and codes: a password could be read in it.

## Taking one

WinSPM's Backup went straight to sending the file to the PC. It offered no choice of the memory card.

On the memory card (guide 3-629): pressing Home or Menu during a backup ends it, and may delete an old backup file.

## Restoring

Never tried here. All of this is from the guide, 2-48 unless marked.

- **A restore that fails or is stopped erases the system.** It does a System Erase and comes back with factory settings. The guide's answer is to restore again, so have a good backup before starting.
- One that works ends with a cold start.
- The system is forced idle while it runs.
- Anything not programmed when the backup was made goes back to factory settings.

The system stops a restore, and so erases itself, when:

- the backup lists fewer modules than the system has
- a real module is out of order with the backup's list
- phantom modules are not last in the list
- the backup is from Hybrid/PBX mode and the processor is modified for Key mode only

So do not restore one system's backup to another with different modules.

## Cold start and frigid start

| Start | Caused by | Programming |
|---|---|---|
| Cold | Restart on the System menu; a power cut | Kept (guide 3-2). All calls drop, and telephones with Extension Status may lose toll restrictions |
| Frigid | System Erase; a failed restore; a forced installation memory card at power-up (guide 2-61) | Erased, back to factory settings |

## With only the processor

Starting a system with just the processor and power modules does not blank it. It gives surrogate mode (guide 2-77): with a PC on the lower RS-232 port, the system can be programmed as if the modules were there, to be backed up and restored at the customer's site. The first step the guide lists is a System Erase, which suggests the old programming is still there until then.

A spare processor run this way might also be a safe place to prove a backup restores, since there are no real modules to disagree with it. That is a guess: the guide does not describe it.

## With the power off

The programming is held by backup power inside the processor module, and only for a while. What that is depends on the processor. None of this has been checked on a real board.

| System | Backup power | Holds memory for | Source |
|---|---|---|---|
| First release | NiCad battery, trickle charged, at least five years' life | 12 to 30 days | *Installation, Programming, & Maintenance*, 1991 (555-610-140) |
| Release 6.0 | "Super capacitor" | 4 to 5 days, then it may return to factory settings | *Release 6.0 System Manager's Guide*, 3-3 and 8-2 |
| Merlin Magix, CKE5 processor | Two NiMH cells | Not stated | [A forum post](https://tek-tips.com/threads/merlin-magix-cke5-processor-battery-how-to-replace-translation-card-questions.1778313), not confirmed |

Those times are for new parts. These systems are decades old, so expect less.

- Keep a backup off the system, and do not leave the system off for days.
- To see whether the memory held, fetch SysSet-up and Labels after turning it back on, and compare them with copies from before.
- Before replacing the part, take a backup: removing it probably clears the memory. The 1991 manual says the battery is charged in place, so do not fit a non-rechargeable cell. Match what is on the board.
