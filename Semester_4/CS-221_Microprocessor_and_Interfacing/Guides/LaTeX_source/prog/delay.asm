       MVI B,10H     ;  7 T
LOOP2: MVI C,FFH     ;  7 T
LOOP1: DCR C         ;  4 T
       JNZ LOOP1     ; 10 T (7 T when it does not jump)
       DCR B         ;  4 T
       JNZ LOOP2     ; 10 T / 7 T
