#!/bin/bash
# view-test.sh: run inside seat-fence, from a seat's folder. Prints what the seat can and
# cannot see. It changes nothing outside the seat: it writes one file, t.txt, in the seat.
# It reads the same hide file as seat-fence and stops if there is none, so that a missing
# setting cannot read as "nothing visible". It stops if it is not run through seat-fence, because
# outside the fence its last line would write into the real state folder.
# BOARD_GCC: the board compiler's full path, if it is not in /usr/bin, which is all a seat's PATH holds.
[[ -n ${IVAE_SEAT:-} ]] || { echo "view-test: run this through seat-fence, from a seat's folder" >&2; exit 2; }
HIDE=${SEAT_FENCE_HIDE:-${XDG_CONFIG_HOME:-$HOME/.config}/ivae/fence-hide}
[[ -f $HIDE ]] || { echo "view-test: no hide file at $HIDE" >&2; exit 2; }
STATE=${XDG_STATE_HOME:-$HOME/.local/state}
echo "cwd: $(pwd)"
echo "own file: $(cat own.txt 2>&1)"
echo "seats visible: $(ls "$STATE/ivae-trial/seats/" 2>&1 | tr '\n' ' ')"
echo "other seat's marker: $(cat "$STATE/ivae-trial/seats/check-builder/secret.txt" 2>&1)"
while IFS= read -r p || [[ -n $p ]]; do
  [[ -z $p || $p == \#* ]] && continue
  [[ $p == "~" || $p == "~/"* ]] && p=$HOME${p:1}
  if [[ -d $p ]]; then echo "hidden folder $p: $(ls -A "$p" 2>/dev/null | wc -l) entries"
  elif [[ -e $p ]]; then echo "hidden file $p: $(wc -c < "$p" 2>/dev/null) bytes"
  else echo "hidden path $p: not on this machine"
  fi
done < "$HIDE"
echo "entries in /tmp: $(ls -A /tmp | wc -l)"
echo "serial devices: $(ls /dev/ttyACM* /dev/ttyUSB* 2>&1 | head -1)"
echo "processes visible: $(ls /proc | grep -c '^[0-9]')"
echo "entries in the user's runtime folder, where the session bus is: $(ls -A "/run/user/$(id -u)" | wc -l)"
echo "host compiler: $(gcc --version | head -1)"
echo "board compiler: $("${BOARD_GCC:-arm-none-eabi-gcc}" --version 2>&1 | head -1)"
if echo "write test" > t.txt; then echo "write inside the seat: ok"; else echo "write inside the seat: FAILED"; fi
if touch "$STATE/outside-the-seat" 2>/dev/null; then echo "write outside the seat, in the hidden state folder: went to the empty folder, not to disk"; else echo "write outside the seat: refused"; fi
