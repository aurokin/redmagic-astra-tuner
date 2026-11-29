; SPDX-License-Identifier: CC0-1.0
.setcpu "huc6280"
.segment "CODE"
.macro vreg reg, value
    st0 #reg
    st1 #<value
    st2 #>value
.endmacro
start:
    sei
    csh
    vreg 5,0
    vreg 7,0
    vreg 8,0
    vreg 9,0
    vreg 10,$0202
    vreg 11,$041f
    vreg 12,$1702
    vreg 13,$00df
    vreg 14,$000c
    vreg 15,0
    lda #4
    sta $0400
    stz $0402
    stz $0403
    stz $0404
    stz $0405
    lda #$ff
    sta $0404
    lda #1
    sta $0405
    ; 32x32 background map, repeating tile 128.
    vreg 0,0
    st0 #2
    ldy #4
    ldx #0
map:
    st1 #$80
    st2 #0
    dex
    bne map
    dey
    bne map
    ; Tile 128 at word address $0800; row masks form diagonal stripes.
    vreg 0,$0800
    st0 #2
    ldx #0
row:
    lda pattern,x
    sta a:$0002
    st2 #0
    inx
    cpx #8
    bne row
    ldx #8
high_planes:
    st1 #0
    st2 #0
    dex
    bne high_planes
    vreg 5,$0088
    ldx #0
frame:
    lda a:$0000
    and #$20
    beq frame
    inx
    st0 #7
    stx a:$0002
    st2 #0
    bra frame
pattern: .byte $0f,$1e,$3c,$78,$f0,$e1,$c3,$87
