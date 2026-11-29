typedef unsigned int u32;

#ifdef NATIVE_AI
static inline void start_audio(void) {
  volatile u32 *ai = (volatile u32 *)0xa4500000;
  volatile u32 *samples = (volatile u32 *)0xa0140000;
  /* Twelve periods of a quiet square wave in both stereo channels. */
  for (unsigned i = 0; i < 768; i++)
    samples[i] = (i & 32) ? 0x00800080u : 0xff80ff80u;
  ai[4] = 1520; /* NTSC DAC clock divided by 1521, about 32 kHz. */
  ai[5] = 15;
  ai[2] = 1;
}

static inline void keep_audio_queued(void) {
  volatile u32 *ai = (volatile u32 *)0xa4500000;
  if ((ai[3] & 0x80000000u) == 0) {
    ai[0] = 0x00140000;
    ai[1] = 768 * 4;
  }
}
#else
/* The original video-only control leaves the audio DMA queue empty. */
static inline void start_audio(void) {}
static inline void keep_audio_queued(void) {}
#endif

void start(void) {
  volatile u32 *vi = (volatile u32 *)0xa4400000;
  volatile u32 *vram = (volatile u32 *)0xa0180000;
  for (unsigned y = 0; y < 248; y++)
    for (unsigned x = 0; x < 320; x++)
      vram[320 * y + x] = ((x + y) & 7) < 4 ? 0xffffffff : 0x000000ff;
  vi[0] = 0x3303;
  vi[1] = 0x180000;
  vi[2] = 320;
  vi[3] = 0x200;
  vi[4] = 0;
  vi[5] = 0x03e52239;
  vi[6] = 0x20d;
  vi[7] = 0xc15;
  vi[8] = 0x0c150c15;
  vi[9] = 0x006c02ec;
  vi[10] = 0x002501ff;
  vi[11] = 0x000e0204;
  vi[12] = 512;
  vi[13] = 1024;
  start_audio();
  unsigned phase = 0;
  for (;;) {
    while (vi[4] >= 500) {
      keep_audio_queued();
    }
    while (vi[4] < 500) {
      keep_audio_queued();
    }
    phase = (phase + 1) & 7;
    vi[1] = 0x180000 + 320 * 4 * phase;
  }
}
