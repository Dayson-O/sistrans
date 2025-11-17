class Transporte:
    def __init__ (self, nome):
        self.nome = nome
    
    def mover(self):
        print(f'O transporte está se movendo...')


class Carro(Transporte):
    def mover(self):
        print(f'O {self.nome} está dirigindo...')
    
class Moto(Transporte):
    def mover(self):
        print(f'A {self.nome} está acelerando...')
    
class Bicicleta(Transporte):
    def mover(self):
        print(f'A {self.nome} está pedalando...')


usuarios = [
    Carro("Carro de Dayson"),
    Moto("Moto de Rose"),
    Bicicleta("Bicicleta de Raíssa")
]

for transporte in usuarios:
    transporte.mover()
    print("-" * 20)