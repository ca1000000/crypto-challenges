# a*U + b*V = gdc(a, b)

def gdc(a, b):
    if b == 0:
        return a
    else:
        return gdc(b, a % b)

def exGDC(a, b):
    print(gdc(a, b))