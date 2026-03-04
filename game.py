import random
import time
from utils import clear

from jogadores.cavaleiro import Cavaleiro
from inimigos import ZumbiLento, VampiroFraco, LoboSombrio, EspiritoFlamejante, FeiticeiroCorrompido, SenhorDasCinzas
from npcs.loja_pocoes import Loja
from npcs.ferreiro import Ferreiro
from npcs.estalagem import Estalagem
from itens.pocao import pocoes_disponiveis

def barra_vida(atual, maximo, tamanho=30):
    proporcao = atual / maximo
    cheio = int(tamanho * proporcao)
    vazio = tamanho - cheio
    barra = "█" * cheio + " " * vazio
    return f"[{barra}] {atual}/{maximo}"

def mostrar_menu_principal(jogador):
    print("\n" + "-"*60)
    print(f"Vida : {barra_vida(jogador.saude, 100)}")
    print(f"Esp  : {barra_vida(0, 100)}")
    print(f"Gold : {jogador.dinheiro} G")
    print("-"*60)
    print("1. Iniciar batalha")
    print("2. Loja de poções")
    print("3. Ferreiro (itens)")
    print("4. Estalagem (curar 30G)")
    print("5. Inventário")
    print("6. Sair")
    return input("Escolha: ")
clear()
    

def consultar_inv(inv, cav=None):
    clear()
    print("--- INVENTÁRIO ---")
    if not inv:
        print("Vazio.")
    else:
        for i, item in enumerate(inv, 1):
            tipo = getattr(item, 'tipo', '')
            if tipo == "poção":
                print(f"{i}. {item.nome} (+{item.valor}) – qtd {item.quantidade}")
            elif tipo == "arma":
                print(f"{i}. {item.nome} (arma) – dano {item.dano}")
            elif tipo == "armadura":
                print(f"{i}. {item.nome} (armadura) – defesa +{item.defesa_extra}")
                

    if cav is None:
        input("Enter para voltar…")
        return

    print("\n--- EQUIPADO ---")
    print(f"Arma equipada    : {getattr(cav, 'arma_nome', 'Nenhuma')}")
    print(f"Armadura equipada: {getattr(cav, 'armadura_nome', 'Nenhuma')}")

    esc = input("\nNº do item para usar/equipar ou Enter para voltar: ")
    clear()
    if not esc.isdigit():
        return
    idx = int(esc) - 1
    if 0 <= idx < len(inv):
        item = inv[idx]
        tipo = getattr(item, 'tipo', '')
        if tipo == "poção":
            item.usar(cav)
            if item.quantidade <= 0:
                inv.pop(idx)
        elif tipo == "arma":
            clear()
            cav.dano += item.dano
            cav.arma_nome = item.nome
            print(f"{item.nome} equipada! Dano agora: {cav.dano}")
            input("\nPressione Enter para continuar...")
            clear()
        elif tipo == "armadura":
            clear()
            cav.reducao_dano = item.defesa_extra
            cav.armadura_nome = item.nome
            print(f"{item.nome} equipada! Redução de dano: {cav.reducao_dano}")
            input("\nPressione Enter para continuar...")
            clear()
    else:
        clear()
        print("Opção inválida.")
        input("\nPressione Enter para continuar...")
        clear()
        return 0
        

def escolher_inimigo():
    clear()
    print("\n--- ESCOLHA SEU DESAFIO ---")
    print("1. Chefe: Senhor das Cinzas")
    print("2. Morto-Vivo (aleatório)")
    escolha = input("Número do inimigo: ")
    if escolha == "1":
        return SenhorDasCinzas()
    else:
        return random.choice([
            ZumbiLento(),
            VampiroFraco(),
            LoboSombrio(),
            EspiritoFlamejante(),
            FeiticeiroCorrompido()
        ])

def batalha(jogador, inimigo):
    clear()
    print(f"\nInimigo: {inimigo.nome} apareceu!")
    while jogador.esta_vivo() and inimigo.esta_vivo():
        print("\n" + "-"*60)
        print(f"{inimigo.nome}: {barra_vida(inimigo.vida, inimigo.vida)}")
        print(f"{jogador.nome} : {barra_vida(jogador.saude, 100)}")
        print("-"*60)
        print("1. Atacar")
        print("2. Defender")
        print("3. Inventário")
        print("4. Sair")
        acao = input("Ação: ")

        if acao == "1":
            clear()
            jogador.atacar(inimigo)
        elif acao == "2":
            clear()
            jogador.entrar_defesa()
        elif acao == "3":
            clear()
            consultar_inv(jogador.inventario, jogador)
        elif acao == "4":
            print("\nAo tentar fugir o inimigo te atacou!")

            dano_fuga = int(inimigo.dano * 1.5)
            print(f"\n{inimigo.nome} aproveita a fuga e causa {dano_fuga} de dano!")
            input("Você conseguiu fugir da batalha.")
            inimigo.atacar(jogador)
            clear()
            return

        if inimigo.esta_vivo():
            inimigo.atacar(jogador)

    if jogador.esta_vivo():
        input(f"Você derrotou {inimigo.nome} e ganhou {inimigo.recompensa}G!")
        jogador.dinheiro += inimigo.recompensa
    else:
        print("\nVocê foi derrotado...")

def main():
    jogador = Cavaleiro("Cavaleiro", dano=20)
    jogador.dinheiro = 100
    jogador.inventario = []
    loja = Loja()
    ferreiro = Ferreiro()
    estalagem = Estalagem()

    while True:
        escolha = mostrar_menu_principal(jogador)
        if escolha == "1":
            inimigo = escolher_inimigo()
            batalha(jogador, inimigo)
        elif escolha == "2":
            clear()
            loja.listar_pocoes()
            try:
                escolha_pocao = int(input("Escolha a poção para comprar: "))
                loja.vender_pocao(jogador, escolha_pocao)
            except ValueError:
                input("Entrada inválida.")
                clear()
        elif escolha == "3":
            clear()
            ferreiro.listar_itens()
            try:
                escolha_item = int(input("Escolha o item para comprar: "))
                ferreiro.vender(jogador, escolha_item)
            except ValueError:
                input("Entrada inválida.")
                clear()
                
        elif escolha == "4":
            clear()
            estalagem.descansar(jogador)
        elif escolha == "5":
            clear()
            consultar_inv(jogador.inventario, jogador)
        elif escolha == "6":
            print("Saindo do jogo...")
            break
        else:
            print("Escolha inválida.")

if __name__ == "__main__":
    main()
