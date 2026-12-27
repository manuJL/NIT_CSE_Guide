      LXI H,F000H    ; first byte
      MVI C,64H      ; 100 bytes = 64H
NEXT: MOV A,M
      OUT FFH        ; send it to the device
      INX H
      DCR C
      JNZ NEXT
      HLT
