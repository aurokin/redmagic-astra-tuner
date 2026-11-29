ENTRY(start)
SECTIONS { . = 0x080000c0; .text : { *(.start) *(.text*) *(.rodata*) } /DISCARD/ : { *(.ARM.exidx*) *(.ARM.attributes*) *(.comment) } }
