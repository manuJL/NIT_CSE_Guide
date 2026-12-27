      MVI A,88H      ; port A out, PC7-PC4 in, PC3-PC0 out
      OUT 03H        ; control register of the 8255
SCAN: MVI B,00H      ; number of the first key in the row
      MVI C,FEH      ; 1111 1110: row 0 is low
ROW:  MOV A,C
      OUT 02H        ; put one row to 0
      IN 02H         ; read the columns
      ANI F0H
      CPI F0H        ; all columns 1: no key in this row
      JNZ FOUND
      MOV A,B
      ADI 04H        ; next row starts 4 keys later
      MOV B,A
      MOV A,C
      RLC            ; move the 0 to the next row
      MOV C,A
      MOV A,B
      CPI 10H        ; 16 keys done?
      JNZ ROW
      JMP SCAN       ; no key pressed: again
FOUND: RLC           ; column 0 is at PC7, comes first
      JNC SHOW       ; the 0 is here
      INR B
      JMP FOUND
SHOW: MOV E,B        ; key number 0 to F
      MVI D,00H
      LXI H,9000H    ; table of the segment codes
      DAD D
      MOV A,M
      OUT 00H        ; port A drives the segments
      JMP SCAN
