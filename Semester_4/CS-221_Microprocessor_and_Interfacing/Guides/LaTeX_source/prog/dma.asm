      MVI A,00H
      OUT 80H        ; channel 0 address, low byte
      MVI A,F0H
      OUT 80H        ; high byte: F000H
      MVI A,63H
      OUT 81H        ; count - 1 = 99 = 63H
      MVI A,80H      ; upper bits 10: memory to device
      OUT 81H
      MVI A,41H      ; stop at the end, channel 0 on
      OUT 88H        ; mode set register
      HLT
