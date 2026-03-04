from itens.arma import armas_disponiveis
from itens.armadura import armaduras_disponiveis
from utils import clear

class Ferreiro:
    def __init__(self):
        self.inventario = armas_disponiveis + armaduras_disponiveis

    def listar_itens(self):
        print("--- Itens disponíveis no ferreiro ---")
        print("\n--- Armas ---")
        for i, arma in enumerate(armas_disponiveis, 1):
            print(f"{i}. {arma.nome} - Preço: {arma.preco}")

        print("\n------------------------------")

        print("\n--- Armaduras ---")
        for i, armadura in enumerate(armaduras_disponiveis, len(armas_disponiveis) + 1):
            print(f"{i}. {armadura.nome} - Preço: {armadura.preco}")

    def vender(self, jogador, escolha: int):
        if 1 <= escolha <= len(self.inventario):
            item = self.inventario[escolha - 1]
            if jogador.dinheiro >= item.preco:
                jogador.dinheiro -= item.preco
                jogador.inventario.append(item)
                input(f"\n{item.nome} foi adicionado ao seu inventário.")
                clear()
            else:
                print("Você não tem ouro suficiente.")
        else:
            print("Escolha inválida.")