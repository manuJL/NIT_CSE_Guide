      LXI H,C200H    ; first data byte
      MVI C,0AH      ; 10 bytes
      XRA A          ; sum (low byte) = 0, CY = 0
      MOV B,A        ; carries (high byte) = 0
NEXT: ADD M          ; A = A + M
      JNC SKIP
      INR B          ; count a carry
SKIP: INX H
      DCR C
      JNZ NEXT
      STA C300H      ; low byte of the sum
      MOV A,B
      STA C301H      ; high byte of the sum
      HLT
