      LXI H,8100H    ; HL points to the first byte
      MVI C,03H      ; three more bytes to compare
      MOV A,M        ; first byte = smallest so far
NEXT: INX H          ; go to the next byte
      CMP M          ; A - M: CY = 1 if A < M
      JC SKIP        ; A is smaller: keep it
      MOV A,M        ; else take the new byte
SKIP: DCR C          ; one byte less to do
      JNZ NEXT
      STA 8200H      ; store the minimum
      HLT
