"""
 cryptography & pycryptodome libraries r being used in this project >_<

    CHALLENGE 01:
    CONVERT FROM HEX 2 BASE64

    A conversão de hex -> b64 pode ser feita através de módulos nativos
    do Python, como

"""
import base64

hexString = "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"
toByte = bytes.fromhex(hexString) # bytes.fromhex vai decodar a string e devolver um byte-object
print(toByte)
decode64 = base64.b64encode(toByte) # encoda os bytes em b64
print(decode64)