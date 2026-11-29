ENTRY(main)
SECTIONS {
  . = 0x08900368;
  .text 0x08900370 : { *(.text*) }
  setmode = 0x08906340;
  setbuf = 0x08906348;
  vblank = 0x08906350;
}
