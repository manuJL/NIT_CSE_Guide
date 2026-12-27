      LDA 4150H      ; BCD number, for example 72H
      MOV B,A        ; keep a copy
      ANI 0FH        ; ones digit
      MOV C,A
      MOV A,B
      ANI F0H        ; tens digit in the upper half
      RRC            ; tens x 8
      MOV D,A
      RRC
      RRC            ; tens x 2
      ADD D          ; tens x 10
      ADD C          ; + ones
      STA 4151H
      HLT
