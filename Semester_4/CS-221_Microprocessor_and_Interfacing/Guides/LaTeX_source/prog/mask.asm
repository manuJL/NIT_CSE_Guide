      MVI A,32H      ; 0011 0010
      ANI F0H        ; keep the upper four bits
      STA C200H      ; 0011 0000 = 30H
      HLT
