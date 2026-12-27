      LXI SP,FF00H
      MVI A,80H      ; 8255: all ports are outputs, mode 0
      OUT 03H        ; control register
AGAIN: LXI H,9000H   ; table of light patterns
      MVI D,04H      ; four steps
NEXT: MOV A,M        ; pattern of this step
      OUT 00H        ; port A drives the lamps
      INX H
      MOV B,M        ; how many units of time
      INX H
      CALL WAIT
      DCR D
      JNZ NEXT
      JMP AGAIN      ; for ever
WAIT: PUSH D
W1:   LXI D,FFFFH    ; one unit is about 0.5 s at 3 MHz
W2:   DCX D
      MOV A,D
      ORA E
      JNZ W2
      DCR B
      JNZ W1
      POP D
      RET
