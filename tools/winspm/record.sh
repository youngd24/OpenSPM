#!/bin/sh
# Record the serial traffic between the WinSPM VM and the phone system into
# wire.strace beside this script. Runs on the Proxmox host as root, with SPM_VM
# set to the VM's number and SPM_PORT to the serial port (/dev/ttyUSB0 if not
# set). Stops by itself after 4 hours; "record.sh stop" stops it sooner.
dir=$(dirname "$(readlink -f "$0")")
if [ "$1" = stop ]; then
    kill -INT "$(cat "$dir/record.pid")" 2>/dev/null
    rm -f "$dir/record.pid"
    exit 0
fi
[ -f "$dir/record.pid" ] && kill -0 "$(cat "$dir/record.pid")" 2>/dev/null && {
    echo "already recording"; exit 1; }
pidfile=/var/run/qemu-server/${SPM_VM:?set SPM_VM to the number of the WinSPM VM}.pid
[ -r "$pidfile" ] || { echo "VM $SPM_VM is not running"; exit 1; }
umask 077
# Keep the last recording and its click list.
stamp=$(date +%Y-%m-%d-%H%M%S)
[ -s "$dir/wire.strace" ] && mv "$dir/wire.strace" "$dir/wire-$stamp.strace"
[ -s "$dir/steps.jsonl" ] && mv "$dir/steps.jsonl" "$dir/steps-$stamp.jsonl"
nohup timeout -s INT 14400 strace -f -p "$(cat "$pidfile")" \
    -P "${SPM_PORT:-/dev/ttyUSB0}" -e trace=read,write,readv,writev -xx -s 4096 -tt \
    -o "$dir/wire.strace" >/dev/null 2>"$dir/record.err" </dev/null &
echo $! > "$dir/record.pid"
sleep 2
cat "$dir/record.err"
