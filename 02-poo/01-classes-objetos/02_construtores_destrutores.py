class Cachorro:
    def __init__(self, nome, cor, acordado=True):
        self.nome = nome
        self.cor = cor
        self.acordado = acordado

    def __del__(self):
        print("removendo...")

    def latir(self):
        print("au au")


c = Cachorro("jason", "branco")
c.latir()