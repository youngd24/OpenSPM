# Watching WinSPM

These record what WinSPM and a Merlin Legend say to each other, which is how [the protocol](../../docs/protocol.md) was worked out. You do not need them to use OpenSPM. They are for learning something new, such as how a memory card backup or a typed name looks on the wire.

They need WinSPM in a virtual machine on a Proxmox host that has the serial cable, with the port passed to the VM. Run them on the host as root. They use `strace` and Python 3.

| File | What it does |
|---|---|
| [record.sh](record.sh) | records the VM's serial traffic |
| [drive.py](drive.py) | clicks in the VM and shows what the click sent and drew |
| [walk.py](walk.py) | opens a list of menus, reads every page and backs out |

```
export SPM_VM=100                # the VM's number
export SPM_PORT=/dev/ttyUSB0     # the serial port; this is the default
./record.sh                      # start; stops by itself after 4 hours
./drive.py shot shot             # screenshot of the VM, shot.png
./drive.py click 264 170 Connect # click at a point on the VM's screen
./drive.py key f1 f5             # press buttons on the Standard SPM screen
python3 walk.py f7 f8 f9         # read the menus under those keys
./record.sh stop
```

Recording watches the VM's process, so the VM and WinSPM are not changed. Clicks and screenshots go through QEMU's control socket. The button positions are for a 1024x768 desktop, with the WinSPM window where it was on the system used here; take a screenshot first and check them in `drive.py`.

## Look only

Open menus and back out. Do not press Enter or confirm anything, and stay out of [the ones that change or interrupt the system](../../docs/menu-tree.md#do-not-open-these-to-explore).

## Keep recordings private

They hold the phone system's configuration, passwords included. Git ignores them here.
