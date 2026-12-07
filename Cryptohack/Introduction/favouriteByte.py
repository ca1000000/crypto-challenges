from pwn import *

hexString = '73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d'
bString = bytes.fromhex(hexString)

for i in range(256):
   xor = ''.join(chr(i ^ b) for b in bString)
   if 'crypto{' in xor:
      print(xor)

   # crypto{0x10_15_my_f4v0ur173_by7e}