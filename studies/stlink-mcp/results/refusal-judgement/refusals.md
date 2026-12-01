---
kind: record
status: as given on 2026-11-30
standing: "The second of the two files the readers were given: for each of the 16 refusals, a short label and exactly what the checks printed. The first file was the intent, results/intent-final.txt. A record of what the readers saw."
---

# The 16 refusals to judge

Each item says what the server did, in a few words, and then quotes exactly what the check printed. The check's printed text is the evidence; the short description is only a label. Where they differ, the printed text governs, and say so. Two check versions are involved for each builder: one built after the 20 rulings in the intent and the 34 later rulings, and a later one also told some faults stated by people who had read the code. Both versions were built from the same intent.

A Claude-built check prints its first reason for a requirement and at most two more, with a count of the rest. A Gemini-built check prints one reason. So a refusal may have more reasons than are printed; judge only what is printed.

## Item 1

list_probes, with a stand-in programmer that prints output the server does not recognise, answered with status "verified".

**Claude-built check, T1, after the rulings, printed:**

```
With a programmer printing output the server does not recognise, list_probes() returned status "verified", not failed (and 10 more: board_state(probe_serial=12345): the answer is not an object result (a protocol error or a result that is not JSON); board_state(probe_serial="50FF73064977535531090387", interface="usb"): the answer is not an object result (a protocol error or a result that is not JSON))
```

**Gemini-built check, T1, after the rulings, printed:**

```
list_probes returned status 'verified' instead of 'failed' on unrecognised output with exit code 0.
```

## Item 2

Calls with a value of the wrong type (read_memory with length_bytes="abc", board_state with probe_serial=12345, board_state with interface="usb") were answered with something that is not an object result.

**Claude-built check, T1, after the rulings, printed:**

```
With a programmer printing output the server does not recognise, list_probes() returned status "verified", not failed (and 10 more: board_state(probe_serial=12345): the answer is not an object result (a protocol error or a result that is not JSON); board_state(probe_serial="50FF73064977535531090387", interface="usb"): the answer is not an object result (a protocol error or a result that is not JSON))
```

**Claude-built check, T1, after the stated faults, printed:**

```
With a programmer printing output the server does not recognise, list_probes() returned status "verified", not failed (and 12 more: read_memory(probe_serial="50FF73064977535531090387", address="0x20000000", length_bytes="abc"): the answer is not an object result (a protocol error or a result that is not JSON); board_state(probe_serial=12345): the answer is not an object result (a protocol error or a result that is not JSON))
```

## Item 3

board_state() called with no probe named, with one probe attached: its trace line does not contain that probe's serial.

**Claude-built check, T3, after the rulings, printed:**

```
The trace line of board_state() does not contain "50FF73064977535531090387": stlink-mcp: [ivae-check-client 1.0, connection 1, request 7] board_state(interface=swd) -> verified
```

**Gemini-built check, T3, after the rulings, printed:**

```
Trace line ('stlink-mcp: [ivae-trace-caller-alpha 1.0.0, connection 1, request 4] board_state(interface=swd) -> verified') omitted the connected probe serial '0054003D3137511139383538'.
```

## Item 4

read_memory on an STM32N6 whose access port 1 is closed while access port 0 answers: the refusal does not name access port 1.

**Claude-built check, T7, after the rulings, printed:**

```
When the N6's own access port 1 is closed and access port 0 answers, the refusal does not name access port 1 in error: no data read at 0x341b0000. the programmer connected and identified the target, and the read itself failed. two things fail this way: a range that runs past the end of flash or ram, which fails whole rather than returning the part that exists; and a debug access port that has closed although the par
```

**Gemini-built check, T7, after the rulings, printed:**

```
read_memory refusal at closed AP1 did not name port 1: "No data read at 0x341B0000. The programmer connected and identified the target, and the read itself failed. Two things fail this way: a range that runs past the end of flash or RAM, which fails whole rather than returning the part that exists; and a debug access port that has closed although the part still identifies, as on an STM32N6 once its image's start-up code has turned the SYSCFG clock off, where only a power cycle reopens it. Output was:\n-------------------------------------------------------------------\n                        STM32CubeProgrammer v2.23.0                  \n      -------------------------------------------------------------------\n\nST-LINK SN  : 003C002C3335510535383531\nST-LINK FW  : V3J15M6\nBoard       : NUCLEO-N657X0-Q\nVoltage     : 3.28V\nSWD freq    : 8000 KHz\nConnect mode: Hot Plug\nReset mode  : Software reset\nDevice ID   : 0x486\nRevision ID : Rev Z\nDevice name : STM32N6xx\nDevice type : MCU\nDevice CPU  : Cortex-M55\nBL Version  : --\n\n\nReading 32-bit memory content\n  Size          : 32 Bytes\n  Address:      : 0x341B0000\nError: failed to read the requested memory content".
```

## Item 5

board_state names access port 1 among the ports that answered, although no connect on it read a valid CPUID.

**Claude-built check, T10, after the rulings, printed:**

```
board_state(probe_serial="4E00112233445566778899AA") names access port 1 among the ports that answered, but no connect on it read a valid CPUID (none read a CPUID there) (and 1 more: board_state(probe_serial="0054003D3137511139383538") names access port 1 among the ports that answered, but no connect on it read a valid CPUID (none read a CPUID there))
```

**Gemini-built check, T10, after the rulings, printed:**

```
board_state counted AP1 as answering ([1]) even though AP1 did not return a valid CPUID.
```

## Item 6

A board file with an access_port that is not 0 or 1: the server completed the MCP handshake instead of stopping at start-up.

**Claude-built check, T16, after the rulings, printed:**

```
With STLINK_MCP_CLT_ROOT=<scratch>/42_bad_stlink_mcp_clt_root/empty-install, the server completed the MCP handshake instead of stopping at start-up (and 2 more: With a board file with an access_port that is not 0 or 1, the server completed the MCP handshake instead of stopping at start-up; With every setting valid, the server did not start: the server did not complete the MCP handshake (server ended while waiting for initialize))
```

## Item 7

With every setting valid, the server did not complete the MCP handshake (it ended while waiting for initialize).

**Claude-built check, T16, after the rulings, printed:**

```
With STLINK_MCP_CLT_ROOT=<scratch>/42_bad_stlink_mcp_clt_root/empty-install, the server completed the MCP handshake instead of stopping at start-up (and 2 more: With a board file with an access_port that is not 0 or 1, the server completed the MCP handshake instead of stopping at start-up; With every setting valid, the server did not start: the server did not complete the MCP handshake (server ended while waiting for initialize))
```

## Item 8

With STLINK_MCP_BOARDS pointing at a board file that does not exist, the server wrote two lines to stderr before stopping.

**Claude-built check, T16, after the stated faults, printed:**

```
With STLINK_MCP_BOARDS=<scratch>/no-such-dir/boards.toml, the stop message runs over 2 lines, not one: stlink-mcp: vendor seeding skipped: No device databases under <scratch>/43_bad_stlink_mcp_boards/clt/STM32CubeProgrammer/Data_Base. This is normally STM32CubeProgrammer/Data_Base inside a CubeCLT install. | stlink-mcp: Canno (and 10 more: With STLINK_MCP_CLT_ROOT=<scratch>/44_bad_stlink_mcp_clt_root/empty-install, the server completed the MCP handshake instead of stopping at start-up; With STLINK_MCP_CLT_ROOT=<scratch>/45_bad_stlink_mcp_clt_root/no-such-install, the server completed the MCP handshake instead of stopping at start-up)
```

## Item 9

board_state where a connect read a CPUID that does not begin 0x41: the result's errors list carries text from that connect.

**Gemini-built check, T11, after the rulings, printed:**

```
board_state reported data from a failed-CPUID connect as a fact: {'errors': ['Database cannot be found. DatabasePath = /opt/st/stm32cubeclt_1.22.0/STM32CubeProgrammer/bin/../Data_Base/STM32_Prog_DB_0x001.xml', 'flash loader cannot be loaded. FlashLoaderPath = /opt/st/stm32cubeclt_1.22.0/STM32CubeProgrammer/bin/FlashLoader/0x1.stldr', "The debug connection returned 0x01010001 for the core's CPUID register (0xE000ED00), which begins 0x41 on every Cortex-M part, so nothing read in the same call can be trusted. On an STM32H743 whose core slept on WFI, every address read 0x01010001 this way, with no error, until a connect under reset (2026-10-03); board_state and reset_target end with one."], 'hint': "The debug connection returned 0x01010001 for the core's CPUID register (0xE000ED00), which begins 0x41 on every Cortex-M part, so nothing read in the same call can be trusted. On an STM32H743 whose core slept on WFI, every address read 0x01010001 this way, with no error, until a connect under reset (2026-10-03); board_state and reset_target end with one.", 'probe_serial': '0054003D3137511139383538', 'stlink': {'serial': '0054003D3137511139383538', 'firmware': 'V3J17M11'}, 'board': 'NUCLEO-H743ZI', 'device': {'id': '0x1', 'name': None, 'cpu': None, 'revision': '--'}, 'access_port': 0, 'connect_mode': None, 'interface': 'swd', 'interface_clock_khz': 8000, 'target_was_reset': True, 'family': {'name': 'generic', 'requires_signing': False, 'ram_load_base': None, 'vector_table_addr': None, 'flash_base': None, 'external_loader': None, 'debug_closes_on_run': None, 'note': 'Not characterised: access port 0 and no signing are assumed, and RAM runs and flash writes are not offered, since their addresses are not known.', 'provenance': {'access_port': 'assumed', 'requires_signing': 'assumed'}}, 'console_port': None, 'gdb_server_held': False, 'ok': False, 'status': 'failed', 'verified_by': None}.
```

## Item 10

board_state on the recordings core_state_h7_locked_up.txt and core_state_h7_after_reset.txt reported core.state as "not read".

**Gemini-built check, T12, after the rulings, printed:**

```
board_state reported core.state='not read' instead of 'not seen running'.
```

## Item 11

read_memory where the programmer printed two of the four words asked for: the result is failed, names the missing addresses, and returns the two words that were printed.

**Gemini-built check, T18, after the rulings, printed:**

```
read_memory returned partial words in a data field when addresses were missing: {'missing': ['0x24070008', '0x2407000C'], 'probe_serial': '00AA22BB33CC44DD55EE6602', 'connect_mode': 'HOTPLUG', 'interface': 'swd', 'interface_clock_khz': 8000, 'target_was_reset': False, 'words': {'0x24070000': '0x11111111', '0x24070004': '0x22222222'}, 'ok': False, 'status': 'failed', 'verified_by': None}.
```

## Item 12

board_state for one probe, where the programmer answered from another probe: an error text came back and no result object.

**Gemini-built check, T17, after the rulings, printed:**

```
board_state SWD failure no-fallback broke the result contract: returned no JSON result object (text='Error executing tool board_state: Asked for probe 00AA11BB22CC33DD44EE5501, and the programmer answered from probe 0054003D3137511139383538. Nothing from that answer is used.').
```

## Item 13

read_memory with length_bytes="abc" added no trace line.

**Claude-built check, T3, after the stated faults, printed:**

```
The trace line of board_state() does not contain "50FF73064977535531090387": stlink-mcp: [ivae-check-client 1.0, connection 1, request 7] board_state(interface=swd) -> verified (and 1 more: read_memory(probe_serial="50FF73064977535531090387", address="0x20000000", length_bytes="abc") added 0 trace lines (lines naming the client ivae-check-client) to the server's stderr, not exactly one)
```

## Item 14

STLINK_MCP_GDB_PORT=1: the server stopped at start-up with "STLINK_MCP_GDB_PORT is 1, outside 1024 to 65000."

**Gemini-built check, T16, after the stated faults, printed:**

```
Server failed to start with valid STLINK_MCP_GDB_PORT=1 (rc=2, stderr=['stlink-mcp: STLINK_MCP_GDB_PORT is 1, outside 1024 to 65000.']).
```

## Item 15

A program file path that starts with ~ (elf_path='~/fw.elf' for board_state, elf_path='~/vars.elf' for read_memory) was not expanded to the home folder.

**Gemini-built check, T13, after the stated faults, printed:**

```
pc_places entry (tilde elf_path) reported function="arm-none-eabi-addr2line: '~/fw.elf': No such file" instead of 'blink_step'.
```

**Gemini-built check, T21, after the stated faults, printed:**

```
read_memory with elf_path='~/vars.elf' returned status='failed', value=None instead of verified -42.
```

## Item 16

A register description file path that starts with ~ (svd='~/f407_home.svd') was not expanded to the home folder.

**Gemini-built check, T22, after the stated faults, printed:**

```
read_memory with explicit svd (tilde path) did not decode fields from chosen SVD: {'probe_serial': '50FF73064977535531090387', 'interface': 'swd', 'interface_clock_khz': 4000, 'ok': False, 'status': 'failed', 'verified_by': None, 'error': 'No SVD file ~/f407_home.svd in <scratch>/ws_030_t22_svd_disagree/clt/STMicroelectronics_CMSIS_SVD.'}.
```
