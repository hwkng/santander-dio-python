from abc import ABC, abstractmethod

class ControleRemoto:
    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass


class ControleTV(ControleRemoto):
    def ligar(self):
        print("Ligando a TV...")
        print("TV Ligada!")

    def desligar(self):
        print("Desligando...")

    @property
    def marca(self):
        return "LG"


class ControleArCondicionado(ControleRemoto):
    def ligar(self):
        print("Ligando a AR...")
        print("AR Ligada!")

    def desligar(self):
        print("Desligando...")
        
    @property
    def marca(self):
        return "Elgin"



controle = ControleTV()
controle.ligar()
controle.desligar()