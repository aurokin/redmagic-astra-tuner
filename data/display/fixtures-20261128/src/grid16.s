.intel_syntax noprefix
.code16
.text
.global start
start:
  cli
  cld
  xor ax,ax
  mov ds,ax
  mov es,ax
  mov ss,ax
  mov sp,0x2000
  # Tile map 0 at 0x800; tile 0 at 0x2000.
  mov di,0x0800
  mov cx,1024
  rep stosw
  mov di,0x2000
  mov cx,8
  mov ax,0xf0
make_row:
  stosw
  rol al,1
  loop make_row
  mov al,1
  out 0x07,al
.if COLOR
  mov al,0x80
  out 0x60,al
  mov word ptr [0xfe00],0x0000
  mov word ptr [0xfe02],0x0fff
.else
  mov al,0xf0
  out 0x1c,al
  mov al,0x10
  out 0x20,al
.endif
  mov al,1
  out 0x14,al
  out 0x00,al
  xor bx,bx
display_start:
  in al,0x02
  cmp al,144
  jae display_start
blank_start:
  in al,0x02
  cmp al,144
  jb blank_start
  inc bl
  mov al,bl
  out 0x10,al
  jmp display_start
