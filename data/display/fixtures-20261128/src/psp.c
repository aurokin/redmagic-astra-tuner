typedef unsigned int u32;
extern int setmode(int, int, int);
extern int setbuf(volatile u32 *, int, int, int);
extern int vblank(void);
int main(void) {
  volatile u32 *vram = (volatile u32 *)0x44000000;
  for (unsigned y = 0; y < 280; y++)
    for (unsigned x = 0; x < 512; x++)
      vram[512 * y + x] = ((x + y) & 7) < 4 ? 0xffffffff : 0xff000000;
  setmode(0, 480, 272);
  unsigned phase = 0;
  for (;;) {
    setbuf(vram + 512 * phase, 512, 3, 1);
    vblank();
    phase = (phase + 1) & 7;
  }
}
