      LXI D,9000H    ; the ten numbers (each 0, 1, 4 ... 81)
      LXI B,9100H    ; place for the results
NEXT: LDAX D         ; A = number
      MVI H,95H      ; table page: root is stored at 9500H + number
      MOV L,A
      MOV A,M        ; look up the root
      STAX B
      INX D
      INX B
      MOV A,E
      CPI 0AH        ; ten numbers done?
      JNZ NEXT
      HLT
