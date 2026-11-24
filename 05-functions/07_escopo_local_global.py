salario = 2000

def salario_bonus(bonus):
    global salario
    salario += bonus
    return salario

novo_sal = salario_bonus(500)
print(novo_sal)