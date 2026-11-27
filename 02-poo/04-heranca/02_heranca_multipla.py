class Animal:
    def __init__(self, nro_patas):
        self.nro_patas = nro_patas

    def __str__(self):
            return f"{self.__class__.__name__}: {''.join([f'{chave} = {valor}' for chave, valor in self.__dict__.items()])}"


class Mamifero(Animal):
    def __init__(self, pelugem, **kw):
        self.pelugem = pelugem
        super().__init__(**kw)

    def __str__(self):
        return self.__class__.__name__


class Ave(Animal):
    def __init__(self, cor_bico, **kw):
        self.cor_bico = cor_bico
        super().__init__(**kw)

    def __str__(self):
        return "GAVIAO"


class Cachorro(Mamifero):
    pass


class Ornitorrinco(Mamifero, Ave):
    def __init__(self, pelugem, cor_bico, nro_patas):
        super().__init__(pelugem=pelugem, cor_bico=cor_bico, nro_patas=nro_patas)
        print(Ornitorrinco.__mro__) # define e exibe a sequência exata de resolução para encontrar métodos e atributos da herança


# cachorro = Cachorro(4, "marrom")
# print(cachorro)

perry = Ornitorrinco(nro_patas = 4, pelugem = "verde", cor_bico = "laranja")
print(perry)