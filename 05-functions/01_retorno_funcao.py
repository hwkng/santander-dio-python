def calcular_total(numeros):
    return sum(numeros)

def return_antecessor_sucessor(numero):
    antecessor  = numero -1
    sucessor    = numero +1

    return antecessor, sucessor


print(calcular_total([22, 67, 82]))
print(return_antecessor_sucessor(10))