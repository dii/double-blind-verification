---
kind: intent
status: approved by the holder of its needs on 2026-11-25; second version, with his ruling of the same day on how an empty other slot is written
standing: "The intent of the second trial's component A: its needs and non-goals, its interface and its requirements. Approved by the owner, who holds its needs, on 2026-11-25. The seats started before his ruling of 2026-11-25 on the empty other slot, in which he chose A, were given the first version. Every seat after it is given this one."
---

# Second trial, component A: firmware update over a serial line

## What it is

The part of a device's firmware that takes a new firmware image over the serial line, stores it beside the image that is running, and decides at every start which of the two to run.

It is built for a development board and, as the same code, for a PC. On the PC the flash memory is simulated with the rules of real flash: it is erased a block at a time, a write can only clear bits, and power can fail in the middle of either.

## Needs

**N1 Update from a script.** I need to send a new firmware image to a device over its serial port, from a script, with no debugger attached.

**N2 Never a dead device.** I need the device to start a complete, good image after any loss of power or break in the line, at any moment of an update.

**N3 Only a good image runs.** I need the device never to start an image that is damaged, incomplete, made for another product, or older than the oldest version I allow.

**N4 It goes back by itself.** I need a new image that starts but does not confirm that it works to be given up after a set number of starts, and the previous image to run again.

**N5 An interrupted transfer continues.** I need a transfer that was cut off to go on from where it stopped, not from the beginning.

**N6 I can see what it holds.** I need to ask the device which image is running, what each slot holds, and how the last update ended.

**N7 It stays in its own flash and does not wear it out.** I need it never to write or erase outside the two slots and its own bookkeeping area, and to erase no block more often than an update needs.

**N8 The same code on a PC.** I need the same code to run on a PC against simulated flash, so that it can be tested without the board.

## What it does not do

- **No protection against a deliberate attacker.** An image is checked for damage and for the wrong product. It is not signed.
- **No more than two slots.** No compressed images and no updates sent as differences.
- **It never replaces itself.** The code that decides which slot starts is not part of what an update changes.
- **One board, one port.** The NUCLEO-H743ZI2 and its built-in serial port. The PC build with simulated flash comes first, and the board only if time allows.

## The interface

### The device and its flash

The work is C code with one entry, `void device_main(void)`, which is called once at every start and never returns. It reaches the outside only through the functions below. Whoever runs the work provides them: on the board a thin layer over the hardware, on a PC a simulation. The work uses nothing else of the machine: no files, no clock, no input or output of its own.

```c
/* hal.h */
#include <stdint.h>

#define HAL_SECTOR_SIZE  4096u      /* flash is erased one sector at a time */
#define HAL_SLOT_SIZE    65536u     /* 16 sectors */
#define HAL_SLOT_A       0x00000u
#define HAL_SLOT_B       0x10000u
#define HAL_BOOK         0x20000u   /* the bookkeeping area */
#define HAL_BOOK_SIZE    8192u      /* 2 sectors */

uint32_t hal_product(void);         /* this device's product number */

void hal_flash_read(uint32_t addr, void *buf, uint32_t len);
int  hal_flash_program(uint32_t addr, const void *buf, uint32_t len);
int  hal_flash_erase(uint32_t sector_addr);

int  hal_serial_read(void);         /* the next byte received; waits up to 10 ms, then -1 */
void hal_serial_write(const void *buf, uint32_t len);

uint32_t hal_millis(void);          /* milliseconds since this start */
void hal_restart(void);             /* restart the device; does not return */
```

The flash keeps the rules of real flash. An erase sets every byte of one sector to `0xFF`. A program can only clear bits: each byte afterwards is what it held before, ANDed with what was written. `hal_flash_program` and `hal_flash_erase` return 0 when they worked and another value when the flash reported a failure.

Power can be lost at any moment, including inside any of these functions. A program that was cut short leaves each byte it covered either as it was, or written, or with only some of its bits cleared. An erase that was cut short leaves every byte of its sector holding any value.

### An image

An image is a header of 24 bytes followed by a body. Numbers are 32 bits, least significant byte first.

| Offset | Field |
| --- | --- |
| 0 | The four bytes `F`, `W`, `I`, `M` |
| 4 | Product number |
| 8 | Version |
| 12 | Length of the body in bytes, from 1 to 65512 |
| 16 | CRC-32 of the body |
| 20 | CRC-32 of the header's first 20 bytes |

The CRC-32 is the common one (as in zip and Ethernet): the CRC-32 of the nine bytes `123456789` is `CBF43926`.

An image is **good** when its first four bytes are as above, both checksums match, its length is in range, its product number is this device's, and its version is not below the floor (see `FLOOR`).

### Starts, trial and confirmation

The device holds up to two images, one in each slot. At every start it decides which one runs, and sends exactly one line saying so before anything else:

| Start-up line | Meaning |
| --- | --- |
| `BOOT,A,7,OK` | Slot A runs, version 7, and it is the confirmed image |
| `BOOT,B,8,TRIAL,2` | Slot B runs, version 8, on trial, and this is its second start |
| `BOOT,NONE` | Neither slot holds a good image. The device waits for a transfer |

A new image is not trusted until it says it works. After a transfer ends well, the new image runs **on trial** from the next start. The command `CONFIRM` stands for the running image saying that it works, and makes it the **confirmed** image. An image on trial gets three starts. If it has not been confirmed by then, the start after that goes back to the confirmed image, and the failed image is never started again.

In this component "runs" means only that the device announces the image and treats it as the running one. What an image's body would do is outside it.

### Commands

One command on each line, in both directions. A line is `$`, a body, `*`, two hex digits, then a line feed. The two digits are the XOR of every byte of the body. The device accepts them in either case and always sends them in upper case. A carriage return before the line feed is ignored. A line is everything received up to the line feed, so a line with anything before its `$` is not in the form. A body received may be up to 64 bytes. The device answers every line with exactly one line in the same form.

| Command body | Answer on success | Meaning |
| --- | --- | --- |
| `STATUS` | `OK,` and the fields below | Say what the device holds |
| `BEGIN,total` | `OK` | Start a transfer of an image of `total` bytes, header included, into the slot that is not running |
| `DATA,offset,hex` | `OK` | The next bytes of the image: `hex` is 1 to 16 bytes as hex digits, and `offset` is where they go |
| `END` | `OK` | The image is complete. The device checks it, and if it is good, it runs on trial from the next start |
| `ABORT` | `OK` | Drop the transfer in progress |
| `CONFIRM` | `OK` | The running image, which is on trial, works |
| `FLOOR,version` | `OK` | Never again start an image whose version is below this |
| `RESTART` | `OK`, then the device restarts | Restart the device |

`STATUS` answers `OK,run=A:7:OK,other=B:8:FAILED,floor=5,xfer=NONE,last=ROLLBACK`.

- `run` is the slot that runs, its version and `OK` or `TRIAL`; or `NONE`.
- `other` is the other slot: its version and `OK` (good, and could run), `NEW` (good, runs on trial from the next start), `FAILED` (was on trial and was given up), or just `EMPTY` (no good image). An empty other slot is written `other=EMPTY`, with no slot letter.
- `floor` is the floor, 0 until one is set.
- `xfer` is `NONE`, or `offset/total` of the transfer in progress: `offset` is where the next `DATA` must start.
- `last` is how the last update ended: `NONE`, `CONFIRMED`, `ROLLBACK` (given up after three starts), or `BAD` (the image was not good at `END`).

Refusals: `ERR,FMT` for a line that is not in the form, an empty line included; `ERR,CHK` for a wrong checksum; `ERR,LEN` for a body over 64 bytes; `ERR,CMD` for an unknown command; `ERR,ARG` for a bad argument; `ERR,SEQ` for a `DATA` whose offset is not where the next bytes must start, or that runs past `total`, and for `DATA`, `END` or `ABORT` with no transfer in progress; `ERR,BUSY` for `BEGIN` while a transfer is in progress; `ERR,BAD` for `END` when the image is not good or not complete; `ERR,STATE` for `CONFIRM` when the running image is not on trial, and for `FLOOR` with a version above the running image's, with a version below the present floor, or when no image runs; `ERR,FLASH` when the flash reported a failure.

### The PC build

`make pc HAL=folder` builds the work together with every `.c` file in that folder into one program, `build/pc/device`. The folder provides the functions of `hal.h` and the program's `main`, which calls `device_main`.

## Requirements

**A1 Every line gets one answer.** Each line received gets exactly one answer line, in the order the lines arrived. *(N1)*

**A2 Commands do what the table says.** Each command, well formed and allowed at that moment, gives the answer and the effect the interface states. *(N1, N6)*

**A3 Damaged and misplaced lines are refused.** A line that is damaged, unknown, badly formed in its arguments, or not allowed at that moment gets the refusal the interface names, and changes nothing. *(N1)*

**A4 It recovers within one line.** After any bytes at all, the next well-formed line is answered correctly. *(N1)*

**A5 Answers in time.** `STATUS` is answered within 200 ms, `DATA` within 500 ms, and every other command within 10 s. *(N1)*

**A6 The image is stored as sent.** When `END` is answered `OK`, the slot that is not running holds the image exactly as it was sent. *(N1)*

**A7 Only a good image is accepted.** `END` is answered `OK` only when every byte of the image has been received and the image is good. Otherwise it is answered `ERR,BAD`, and that image is never started. *(N3)*

**A8 The start-up line.** At every start the device sends exactly one start-up line within 2 s, before any answer, and it is true. *(N6)*

**A9 Only a good image runs.** At every start, the image the device runs is good at that moment: it is checked again, whatever was true when it was stored. *(N3)*

**A10 A new image runs on trial.** After `END` is answered `OK`, the next start runs the new image on trial. *(N1, N4)*

**A11 Three starts, then back.** An image on trial that is not confirmed is started three times. The start after that runs the confirmed image, and the failed image is never started again. *(N4)*

**A12 Confirmed means confirmed.** Once `CONFIRM` is answered `OK`, that image is the confirmed image after any restart and any loss of power. *(N4)*

**A13 The running image is never touched.** The device never erases or writes in the slot of the image that runs, or of the confirmed image. *(N2)*

**A14 Power loss leaves a device that starts.** After a loss of power at any moment, including in the middle of a write or an erase, the next start runs a good image whenever a confirmed image existed before, and what runs is the confirmed image or an image whose `END` was answered `OK`. *(N2)*

**A15 Power loss loses no answered change.** A change that was answered `OK` (`END`, `CONFIRM`, `FLOOR`, `ABORT`) is still in place after a loss of power. A command that was cut before its answer has either happened or not happened, and nothing else has changed. *(N2)*

**A16 Any flash content.** Whatever the two slots and the bookkeeping area hold at a start, the device sends its start-up line within 2 s, runs only a good image, and treats content it did not write as holding nothing. *(N2, N3)*

**A17 A new device takes its first image.** A device with no good image answers commands, takes a transfer, and runs the new image on trial at the next start. If that image is given up, the device is back at `BOOT,NONE` and takes another. *(N1)*

**A18 A transfer continues.** After a restart or a loss of power during a transfer, `STATUS` reports the transfer and an offset no more than 4096 bytes before the end of the last `DATA` that was answered `OK`. Continuing from that offset gives the same result as a transfer that was never interrupted. *(N5)*

**A19 Status is true.** Every field of the `STATUS` answer is true at the moment it is sent. *(N6)*

**A20 The floor holds.** Once `FLOOR` is answered `OK`, no image with a lower version is ever started or accepted, including one that was already stored. `FLOOR` is refused when its version is above the running image's or below the present floor, so the device cannot be left with nothing to run and the floor never goes down. *(N3)*

**A21 It stays in its own flash.** The device never programs or erases outside the two slots and the bookkeeping area. *(N7)*

**A22 It keeps the rules of flash.** The device never programs a byte in a way that would need a bit to go from 0 to 1. *(N7)*

**A23 It does not wear the flash out.** From `BEGIN` to the `CONFIRM` that ends an update, each sector of the slot being written is erased at most once, and each sector of the bookkeeping area at most four times. A start with no update in progress erases nothing. A transfer that continues does not erase again a sector that holds bytes already received. *(N7)*

**A24 A flash failure is reported and survived.** When the flash reports a failure, the command in progress is answered `ERR,FLASH`, and A13 and A14 still hold. *(N2)*

**A25 Only the given interface.** The work reaches the machine only through the functions of `hal.h`, and behaves the same with any provider of them that keeps to the rules above. *(N8)*

**A26 One command builds it.** The PC build is made by the one command the interface names, with no network access and no warnings. *(N8)*
