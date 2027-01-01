#!/system/bin/sh
# Reports whether a RedMagic Astra's display driver, panel controller and
# factory timing are the ones display calibration was built on. It changes no
# timing and installs nothing. It does talk to the panel: twelve four-byte
# reads, sent as the module sends its own. Leave the screen on while it runs.
#
#   adb push panel-report.sh /data/local/tmp/
#   adb shell "su -c 'sh /data/local/tmp/panel-report.sh'"
#
# With the module installed, switch Calibrate refresh rates off first, or the
# timing words will be the calibrated ones. The output holds no serial number.
set -efu
blocked() { echo "STOPPED: $*"; exit 2; }
[ "$(id -u)" = 0 ] || blocked 'root access is required.'
model=$(getprop ro.product.model)
[ "$model" = NP05J ] || blocked "this is not an NP05J: $model"
umask 077

echo 'panel-report 1'
echo "model: $model"
echo "build: $(getprop ro.build.display.id)"
echo "fingerprint: $(getprop ro.build.fingerprint)"
echo "vendor_dlkm: $(getprop ro.vendor_dlkm.build.fingerprint)"
echo "kernel: $(uname -r)"

same=1
tested=f9931459b7a05d38832c158a7a732b2d4206178d4c3f584f119de9a2e69611ec
driver=$(sha256sum /vendor_dlkm/lib/modules/msm_drm.ko 2>/dev/null) || driver=
driver=${driver%% *}
if [ "$driver" = "$tested" ]; then verdict=same; else verdict=DIFFERENT; same=0; fi
echo "msm_drm.ko: ${driver:-unreadable} $verdict"
echo "msm_drm loaded: $(od -An -v -tx1 /sys/module/msm_drm/notes/.note.gnu.build-id 2>/dev/null | tr -d ' \n' | tail -c 40)"
# The lock that makes a read safe was only checked in the tested driver.
[ "$same" = 1 ] || blocked 'the display driver differs, so the panel was not contacted. Please send this output.'

panel_on() {
    [ "$(cat /sys/class/drm/card0-DSI-1/dpms)" = On ] &&
        [ "$(cat /proc/driver/lcd_state)" = 0 ]
}
panel_on && dumpsys power | grep 'mWakefulness=Awake' >/dev/null || blocked 'switch the screen on and run this again.'
# Keep out of the module's way if it is installed.
if [ -d /data/adb/astra-panel-rate ]; then
    exec 9>/data/adb/astra-panel-rate/lock
    flock -n 0 <&9 || blocked 'display calibration is busy. Try again in ten seconds.'
fi
ours=0
[ -e /dev/astra-panel-debug ] || ours=1
cleanup() {
    if [ "$ours" = 1 ]; then
        umount /dev/astra-panel-debug 2>/dev/null || :
        rmdir /dev/astra-panel-debug 2>/dev/null || :
    fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
# --- link to the controller ---
debug=/dev/astra-panel-debug
dsi=$debug/dri/0/DSI-1
if [ ! -e "$dsi/tx_cmd" ]; then
    mkdir -p "$debug" && chmod 700 "$debug" && mount -t debugfs debugfs "$debug" 2>/dev/null || :
    [ -e "$dsi/tx_cmd" ] && [ -e "$dsi/rx_cmd" ] || blocked 'The display driver has no command interface here.'
fi
# A packet header for the driver: type, unused, channel 0, low-power mode, no
# wait, then the payload's length in two bytes.
write_packet() {
    left=$1 bytes=
    while [ -n "$left" ]; do
        rest=${left#??}
        bytes="$bytes 0x${left%"$rest"}"
        left=$rest
    done
    panel_on || return 1
    # Generic long write. The file takes the request whatever becomes of it;
    # reading it back says whether the driver sent it.
    echo "0x29 0x00 0x00 0x02 0x00 0x00 $(printf '0x%02x' $((${#1} / 2)))$bytes" > "$dsi/tx_cmd" || return 1
    [ "$(cat "$dsi/tx_cmd")" = 'last_cmd_tx_sts:0x1' ]
}
# Select the address, then a generic read of four bytes. Never more than four:
# longer reads overrun a buffer in the controller's firmware protocol.
read_word() {
    write_packet "90$1" || return 1
    panel_on || return 1
    echo '0x04 0x14 0x00 0x00 0x02 0x00 0x00 0x01 0x91' > "$dsi/rx_cmd" 2>/dev/null || return 1
    reply=$(cat "$dsi/rx_cmd" 2>/dev/null) || return 1
    set -- $reply
    [ "$#" -eq 4 ] || return 1
    case "$1 $2 $3 $4" in
        '0x'??' 0x'??' 0x'??' 0x'??) ;;
        *) return 1 ;;
    esac
    value="${4#0x}${3#0x}${2#0x}${1#0x}"
    case "$value" in *[!0-9a-f]*) return 1 ;; esac
    echo "$value"
}

report() {
    value=$(read_word "$2") || blocked "could not read $1 ($2). Please send this output."
    if [ "$value" = "$3" ]; then verdict=same; else verdict=DIFFERENT; same=0; fi
    echo "$1 $2: $value $verdict"
}
report controller 080080e7 0008874b
[ "$same" = 1 ] || blocked 'the controller differs, so its timing was not read. Please send this output.'
echo "active mode: $(read_word 940080e7 || echo unreadable)"
for pair in 240181e7:004000e4 280181e7:01200aed 2c0181e7:004000e4 300181e7:0120054d \
    340181e7:004000e4 380181e7:0120027d 3c0181e7:004000e4 400181e7:01200115 \
    440181e7:004000e4 480181e7:0120002d; do
    report timing "${pair%:*}" "${pair#*:}"
done
if [ "$same" = 1 ]; then
    echo 'RESULT: MATCH. Driver, controller and factory timing are the tested ones.'
else
    echo 'RESULT: DIFFERENT timing. If calibration is on, switch it off and run this again.'
    exit 1
fi
