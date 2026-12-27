      LXI H,9000H    ; [9000H] = number of bytes
      MOV C,M        ; C = counter
      XRA A          ; A = 0, the largest so far
NEXT: INX H
      CMP M          ; A - M
      JNC SKIP       ; A >= M: keep A
      MOV A,M        ; else take the larger byte
SKIP: DCR C
      JNZ NEXT
      STA 9100H      ; store the largest number
      HLT
