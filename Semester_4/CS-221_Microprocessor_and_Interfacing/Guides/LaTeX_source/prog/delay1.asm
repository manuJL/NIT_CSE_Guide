       LXI D,FFFFH   ; 10 T
LOOP:  DCX D         ;  6 T
       MOV A,D       ;  4 T
       ORA E         ;  4 T   DCX sets no flags, so test D and E
       JNZ LOOP      ; 10 / 7 T
