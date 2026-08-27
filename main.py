def salom():
    print("Assalomu alaykum!")

    salom()

def ism():
    print("Mening ismim: Firdavs")

    ism()

def kvadrat(son):
    return son ** 2

def juftmi(son):
    if son % 2 == 0:
        print(f"{son} - juft son")
    else:
        print(f"{son} - toq son")

def yigindi(a, b):
    return a + b

def katta(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "Sonlar o'zaro teng"

def salom_ber(ism_str):
    print(f"Salom, {ism_str}!")

def daraja(a, b):
    return a ** b