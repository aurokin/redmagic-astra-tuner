ENTRY(start)
SECTIONS {
 . = 0x80000400;
 .text 0x80000400 : { *(.text*) }
}
