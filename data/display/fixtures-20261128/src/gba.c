typedef unsigned short u16;
#define REG(addr) (*(volatile u16 *)(addr))
__attribute__((section(".start"), noreturn)) void start(void) {
  REG(0x4000000) = 0x80;
  REG(0x4000008) = 0x1f00;
  volatile u16 *tile = (u16 *)0x6000000, *map = (u16 *)0x600f800;
  for (unsigned y = 0; y < 8; y++) {
    tile[2 * y] = y == 0 ? 0x1111 : 1;
    tile[2 * y + 1] = y == 0 ? 0x1111 : 0;
  }
  for (unsigned i = 0; i < 1024; i++)
    map[i] = 0;
  REG(0x5000000) = 0;
  REG(0x5000002) = 0x7fff;
  REG(0x4000000) = 0x100;
  unsigned phase = 0;
  for (;;) {
    while (REG(0x4000006) >= 160) {
    }
    while (REG(0x4000006) < 160) {
    }
    REG(0x4000010) = ++phase;
  }
}
