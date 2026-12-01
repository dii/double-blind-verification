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
