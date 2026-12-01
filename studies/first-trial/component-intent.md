---
kind: intent
status: approved by the holder of its needs, fourth version; header edited for publication on 29 November 2026, body unchanged
standing: "The intent of the first trial's component: what it is, its needs, what it does not do, its interface and its requirements. Drafted by the session on 2026-11-23 for the owner, who holds its needs. He approved the needs, the non-goals, the interface and the requirements of the first draft, answered its two questions, and then approved what that added, saying that it was all good. Approved by the owner as the holder of its needs: the second draft on 2026-11-23; on 2026-11-25 the six clarifications in clarifications.md, all of which he approved, folded in here as the third version; and on 2026-11-25 a seventh, on what a line is, where he chose option A (a line is everything up to the line feed), which makes the fourth. The seats that started before that ruling were given the third version; every seat after it is given this one. It moves to the component's own repository when that exists."
---

# Trial component: a settings store over a serial line

## What it is

Firmware for a development board, and the same code built for a PC. A script sends it short text commands over a serial line to set and read a few named settings. The board keeps them in its flash memory, so they are still there after a reset or a power cut.

It is small on purpose. It is also the kind of part where reading the code tells a reviewer little: what matters is what the board does when the power goes in the middle of a write, or when commands arrive faster than it can store them.

## Needs

**N1 Settings from a script.** I need to set, read and list a few named settings on a device over its serial port, from a script, with no debugger attached.

**N2 Settings that survive.** I need each setting to be the same after a reset or a loss of power, including one that happens in the middle of a change.

**N3 No acting on a damaged command.** I need the device to refuse a command that was damaged or malformed on the way, to tell me so, and to carry on.

**N4 The PC build means something.** I need the PC build to behave as the board does over the serial line, so that what I learn on the PC holds on the board.

**N5 Numbers that stay in range.** I need a setting to be either text or a whole number with a range, and a number setting never to hold a value outside its range.

**N6 Start-up line or silence, my choice.** I need to choose whether the device says it is ready after it starts, or stays silent until spoken to.

## What it does not do

- **No security.** Anyone on the serial line can read and change every setting.
- **No more than eight settings**, and no setting longer than 16 characters.
- **No target for flash wear.** It is not required to spread or limit erases.
- **No second serial port, no other board.** One board (NUCLEO-H743ZI2), its built-in serial port, 115200 baud, 8 data bits, no parity, 1 stop bit, no flow control.

## The interface

One command per line. A line is `$`, a body, `*`, two hex digits, then a line feed. The two digits are the XOR of every byte of the body. The device accepts them in either case and always sends them in upper case. A carriage return before the line feed is ignored. A line is everything received up to the line feed, so a line with anything before its `$` is not in the form: it gets `ERR,FMT` and changes nothing. The device answers every line with exactly one line in the same form.

| Command body | Answer on success | Meaning |
| --- | --- | --- |
| `SET,name,value` | `OK` | Store the value under the name |
| `GET,name` | `OK,value` | Read one setting |
| `NUM,name,min,max` | `OK` | Make a number setting with that range; its value starts at `min` |
| `DEL,name` | `OK` | Remove one setting |
| `INFO,name` | `OK,text` or `OK,num,min,max` | Say which kind a setting is |
| `HELLO,ON` or `HELLO,OFF` | `OK` | Switch the start-up line on or off |
| `LIST` | `OK,name=value,...` in name order, or `OK` when empty | Read all settings |
| `VER` | `OK,version text` | Say which build this is |

A name is 1 to 8 characters from `a` to `z`, `0` to `9` and `_`. A value is 0 to 16 printable ASCII characters, without `$`, `*`, `,` or `=`. `SET` on a name that is not stored makes a text setting.

A number is a whole number from -2147483648 to 2147483647. It is written as an optional minus sign, then digits with no leading zero, or `0` alone. Anything else is not a number. `NUM` needs `min` no greater than `max` and a name that is not stored yet. `SET` on a number setting takes a number inside its range.

The start-up line is `RDY,version text`. It is off until switched on, and the switch is not one of the eight settings.

Refusals: `ERR,FMT` for a line that is not in the form above, an empty line included, `ERR,CHK` for a wrong checksum, `ERR,LEN` for a body over 64 bytes, `ERR,CMD` for an unknown command, `ERR,ARG` for a bad name or value, `ERR,NONE` for a name that is not stored, `ERR,RNG` for a value that is not a number inside a number setting's range, `ERR,FULL` when eight settings are stored and a ninth is made. The 64-byte limit is on what the device receives; an answer may be longer.

**The PC build** is one program. It reads commands on standard input and writes answers on standard output. It keeps its settings in the file named as its first argument. Ending the program at any moment stands for a power cut, and starting it again for power returning.

## Requirements

**C1 Every line gets one answer.** Each line received gets exactly one answer line, in the order the lines arrived. *(N1)*

**C2 Commands do what the table says.** Each command in the table, well formed, gives the answer and the effect the table states. *(N1)*

**C3 Answers in time.** `GET`, `LIST`, `VER` and `INFO` are answered within 200 ms, and `SET`, `DEL`, `NUM` and `HELLO` within 5 s. *(N1)*

**C4 Nothing lost at full speed.** 100 well-formed commands sent one after another with no pause, at 115200 baud, get 100 answers, each the right one. *(N1)*

**C5 Stored means stored.** Once `SET`, `NUM`, `DEL` or `HELLO` has been answered `OK`, the change is still in place after a reset and after a loss of power. *(N2)*

**C6 A power cut leaves old or new.** If power is lost at any moment during a `SET`, `NUM`, `DEL` or `HELLO`, then after power returns what that command was changing is either as it was before or as the command asked, and everything else stored is unchanged. *(N2)*

**C7 It comes back.** After a reset or after power returns, the device answers commands within 2 s, whatever is in its flash. *(N2)*

**C8 Unknown flash content is empty.** Flash content the device did not write itself is treated as no settings stored and the start-up line off, and never as a setting. *(N2)*

**C9 It stays in its own flash.** The build states which part of flash holds the settings, and the device never writes or erases outside that part. *(N2)*

**C10 Damaged lines are refused.** A line that is not in the form, or has a wrong checksum, a body over 64 bytes, an unknown command, or a bad name or value, gets the refusal the interface names, and changes no setting. *(N3)*

**C11 It recovers within one line.** After any bytes at all, the next well-formed line is answered correctly. *(N3)*

**C12 Same bytes on the PC.** The PC build, fed the same bytes, gives the same answer bytes as the board, keeping its settings in a file. *(N4)*

**C13 One command builds each.** The PC build and the board build are each made by one documented command, with no network access. *(N4)*

**C14 Numbers stay in range.** `SET` on a number setting with a value that is not a whole number inside its range is refused with `ERR,RNG`, and the setting keeps its value. *(N5)*

**C15 The start-up line only when switched on.** With the start-up line on, the device sends exactly one line, `RDY,version text`, within 2 s of a reset or of power returning, before any answer. With it off, the device sends nothing until it has received a line. *(N6)*
