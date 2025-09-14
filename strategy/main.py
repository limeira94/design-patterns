"""
Esse é um exemplo horrível pois utiliza uma classe com várias 
responsabilidades.
Quebra o princípio da responsabilidade única (SRP) do SOLID.
A classe Pedido deveria ter a responsabilidade de gerenciar os pedidos
e não calcular o frete.
Esse bloco de if/else pode ficar maior com o tempo e se tornar
difícil de manter.
"""
class Pedido:
    def __init__(self, peso, metodo_frete):
        self.peso = peso
        self.metodo_frete = metodo_frete

    def calcular_frete(self):
        if self.metodo_frete == 'sedex':
            return self.peso * 5.50
        elif self.metodo_frete == 'pac':
            return self.peso * 3.20
        elif self.metodo_frete == 'local':
            return 10.00
        else:
            raise ValueError("Método de frete desconhecido")

"""
Solução com Strategy
- Strategy interface: define um método que todas as estratégias devem implementar.
- Concrete Strategies: implementa uma classe para cada método de frete.
- Context: a classe que utiliza uma estratégia, não conhece os detalhes de cada
algoritmo de frete, apena sabe como usar.
"""

from abc import ABC, abstractmethod

# Strategy interface
class FreteStrategy(ABC):
    @abstractmethod
    def calcular(self, peso):
        pass

# Strategy concrete implementations
class FreteSedex(FreteStrategy):
    def calcular(self, peso):
        return peso * 5.50
    
class FretePac(FreteStrategy):
    def calcular(self, peso):
        return peso * 3.20
    
class FreteLocal(FreteStrategy):
    def calcular(self, peso):
        return 10.00

"""
O Contexto é a classe que vai usar uma das estratégias. Ele não se importa
qual estratégia está sendo usada, apenas que ela siga a interface FreteStrategy.
O Contexto não conhece os detalhes de cada estratégia, ele deve trabalhar com todas
através da interface.
"""
class CalculadorFrete:
    def __init__(self, strategy: FreteStrategy):
        self.strategy = strategy
        
    @property
    def strategy(self) -> FreteStrategy:
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: FreteStrategy):
        self._strategy = strategy
        
    def execute_calculo(self, peso: float) -> float:
        return self._strategy.calcular(peso)
    

if __name__ == "__main__":
    ### Código do cliente ###
    peso = 10.0
    
    estrategia_sedex = FreteSedex() # Instancia a estratégia desejada
    calculador = CalculadorFrete(estrategia_sedex) # seta a estratégia no contexto
    custo_sedex = calculador.execute_calculo(peso) # faz o cálculo do frete
    print(f"Custo do frete Sedex: R$ {custo_sedex:.2f}")
    