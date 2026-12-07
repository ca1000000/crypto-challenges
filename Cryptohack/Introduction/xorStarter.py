from pwn import *

string = 'label'
integer = 13

print("crypto{")
for i in string:
    x = xor(ord(i), integer)
    print(x)
print("}")

