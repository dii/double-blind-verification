---
kind: intent
status: approved by the holder of the needs on 2026-11-25. This page does not record how the approval was given. The intent carries these needs word for word.
standing: "The needs and the non-goals of the second trial's component A, drafted for the owner to approve or change. Nothing is built from this page until he has approved it. Its requirements and interface are written after that, from the approved needs."
---

# Second trial, component A: firmware update over a serial line

## What it is

The part of a device's firmware that takes a new firmware image over the serial line, stores it beside the image that is running, and decides at every start which of the two to run.

It is built for a development board and, as the same code, for a PC. On the PC the flash memory is simulated with the rules of real flash: it is erased a block at a time, a write can only clear bits, and power can fail in the middle of either.

It is the kind of part where one fault makes a device that cannot be recovered without opening it. Reading the code tells a reviewer little: what matters is what the device does when power goes at the worst moment.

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

## What the owner was asked

The owner was asked to approve these needs and non-goals, or to change them. A short comment of approval was enough. He was told that the requirements, the commands and the interface to the flash would come to him next, written from what he approved.
