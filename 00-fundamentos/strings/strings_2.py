nome = "Fabricio"
idade = 22
profissao = "Programador"
linguagem = "Python"

dados = {"nome": "Fabricio", "idade": 22}
print("Nome {nome} e idade {idade}".format(**dados))

print("Nome: %s, idade: %d" % (nome, idade))
print("Nome {} e idade {}".format(nome, idade))
print("Nome {nome} e idade {idade}".format(nome=nome, idade=idade))