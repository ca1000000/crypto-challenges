from pwn import *

hexString = '0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104'
bString = bytes.fromhex(hexString)

# we have the ciphertext and 'crypto{' - a piece of the flag.
# flag XOR key = ciphertext

flag = 'crypto{'.encode()

key = xor(bString[:7], flag)
print(key) # add y
key = key + b'y'

flag = xor(key, bString)
print(flag)

