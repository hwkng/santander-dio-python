class Bicicleta:
    def __init__(self, cor, modelo, ano, preco):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.preco = preco


    def buzinar(self):
        print("plim plim")

    def parar(self):
        print("parando a bike...")
        print("bike parada.")

    def pedalar(self):
        print("pedalando!!!")

    def __str__(self):
        return f"{self.__class__.__name__}: {''.join([f'{chave} = {valor}' for chave, valor in self.__dict__.items()])}"

bike1 = Bicicleta("azul", "barra forte", "1990", "600")
bike1.buzinar()
bike1.pedalar()

print(bike1.modelo, bike1.ano)