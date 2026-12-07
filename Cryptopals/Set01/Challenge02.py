"""

    CHALLENGE 02:  Fixed XOR
    Write a function that takes two equal-length buffers
    and produces their XOR combination.

    *) ord('a') = char a -> int [correspondente da tabela ascii]
       bin(1) = número p binario
       xor => '^'
        true = 0 ^ 1
        false = 0 ^ 0 ou 1 ^ 1
        xor aplicado duas vezes é a mesma coisa que não ter aplicado nada
"""


stringA = "1c0111001f010100061a024b53535009181c"
stringB = "686974207468652062756c6c277320657965"

intStringA = int(stringA, 16)
intStringB = int(stringB, 16)

xorString = hex(intStringA ^ intStringB)
print(xorString) # 746865206b696420646f6e277420706c6179