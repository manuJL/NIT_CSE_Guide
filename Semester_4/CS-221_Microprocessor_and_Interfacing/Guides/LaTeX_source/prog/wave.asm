START: MVI A,01H     ;  7 T
       OUT 02H       ; 10 T   output goes to 1
       MVI C,7FH     ;  7 T   127 rounds
HIGH:  DCR C         ;  4 T
       JNZ HIGH      ; 10 / 7 T
       MVI A,00H     ;  7 T
       OUT 02H       ; 10 T   output goes to 0
       MVI C,53H     ;  7 T   83 rounds
LOW:   DCR C         ;  4 T
       JNZ LOW       ; 10 / 7 T
       MVI B,00H     ;  7 T   only to use up time
       JMP START     ; 10 T
