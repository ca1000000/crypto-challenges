from pwn import *
'''
KEY1 = a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313
KEY2 ^ KEY1 = 37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e
KEY2 ^ KEY3 = c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1
FLAG ^ KEY1 ^ KEY3 ^ KEY2 = 04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf
'''
KEY1 = 'a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313'
bKey1 = bytes.fromhex(KEY1)

# key1 XOR key2 = x -> key1 = x XOR key2
xorKey1Key2 = '37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e'
bxorKey1Key2 = bytes.fromhex(xorKey1Key2)
KEY2 = xor(bxorKey1Key2, bKey1)

xorKey2Key3 = 'c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1'
bxorKey2Key3 = bytes.fromhex(xorKey2Key3)
KEY3 = xor(bxorKey2Key3, KEY2)

KEY4 = '04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf'
bKEY4 = bytes.fromhex(KEY4)
flag = xor(bKEY4, KEY3, KEY2, bKey1)
print(flag)

