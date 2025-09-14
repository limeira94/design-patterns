"""
O Simple Factory não é um dos 23 padrões de projeto GOF, mas é um padrão
extremamente útil. Ele serve como uma introdução aos padrões de projeto
Factory Method e Abstract Factory.
O Simple Factory encapsula a lógica de criação de objetos em uma única classe.
Uso:
- A criação de objetos é complexa.
- Você quer desacoplar o cliente das classes concretas.
- Você quer centralizar a decisão de qual classe instanciar.
"""
# Abordagem Ruim - Cliente acoplado às classes concretas
tipo_veiculo = 'carro'
veiculo = None

if tipo_veiculo == 'carro':
    veiculo = Carro()
elif tipo_veiculo == 'moto':
    veiculo = Moto()
elif tipo_veiculo == 'caminhao':
    veiculo = Caminhao()

veiculo.mover()


"""
O Problema é que o cliente precisa conhecer todas as classes de veículos
e a lógica de decisão está espalhada.
Se for adicionado uma classe Bicicleta(), será necessário alterar este if/elif
em todos os lugares onde veículos são criados.
A solução é criar uma fábrica para cuidar da criação dos veículos.
O problema dessa design pattern é quebrar o principio Open/Closed (OCP) do SOLID.
"""
from abc import ABC, abstractmethod

class Veiculo(ABC):
    @abstractmethod
    def mover(self):
        pass
    
class Carro(Veiculo):
    def mover(self):
        print("O carro está se movendo")

class Moto(Veiculo):
    def mover(self):
        print("A moto está se movendo")
        
class Caminhao(Veiculo):
    def mover(self):
        print("O caminhão está se movendo")
        
class FactoryVeiculo:
    @staticmethod
    def criar_veiculo(tipo):
        if tipo == 'carro':
            return Carro()
        elif tipo == 'moto':
            return Moto()
        elif tipo == 'caminhao':
            return Caminhao()
        raise ValueError(f"Tipo de veículo desconhecido: {tipo}")

# código Cliente
if __name__ == "__main__":
    try:
        my_car = FactoryVeiculo.criar_veiculo('carro')
        my_car.mover()

        my_moto = FactoryVeiculo.criar_veiculo('moto')
        my_moto.mover()

        my_caminhao = FactoryVeiculo.criar_veiculo('caminhao')
        my_caminhao.mover()

    except ValueError as e:
        print(e)