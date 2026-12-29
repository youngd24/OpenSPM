# What we have learned about backups

From one Merlin Legend, release 6.1 V11.1, and one backup taken with WinSPM. The bytes on the wire are in [protocol.md](protocol.md#backup), and what is planned is in [ROADMAP.md](../ROADMAP.md#1-back-up-to-a-file).

## The file

- It was 72,448 bytes. The programming guide says backups from release 1.1 are compressed, to about 70,000 to 85,000 bytes. This one was that size but not compressed: the posted messages read as plain text in it, and zlib takes it to 2,822 bytes.
- WinSPM saves it as an `.AMS` file. That file was the same size as the data received, and matched it at all of the 46 places compared.
- Treat it as holding passwords and codes: a password could be read in it.

## Taking one

WinSPM's Backup went straight to sending the file to the PC. It offered no choice of the memory card.
