from itens.pocao import pocoes_disponiveis, Pocao
from utils import clear

class Loja:
    def listar_pocoes(self):
        print("--- Loja de Poções ---")
        for i, pocao in enumerate(pocoes_disponiveis, 1):
            print(f"{i}. {pocao.nome} ({pocao.efeito}) - Valor: {pocao.valor} - Preço: {pocao.preco}")

    def vender_pocao(self, jogador, escolha: int):
        if 1 <= escolha <= len(pocoes_disponiveis):
            base = pocoes_disponiveis[escolha - 1]
            nova_pocao = Pocao(base.nome, base.efeito, base.valor, base.preco)

            if jogador.dinheiro >= nova_pocao.preco:
                jogador.dinheiro -= nova_pocao.preco
                jogador.inventario.append(nova_pocao)
                input(f"{nova_pocao.nome} foi adicionada ao seu inventário.")
                clear()
            else:
                print("Você não tem ouro suficiente.")
        else:
            print("Escolha inválida.")
