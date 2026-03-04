from jogadores.jogador import Jogador

class Cavaleiro(Jogador):
    def __init__(self, nome: str, dano: int = 20):
        super().__init__(nome, dano)
        self.armadura_nome = ""
        self.reducao_dano = 0
        self.bloqueando = False

    def atacar(self, inimigo):
        print(f"{self.nome} desfere um golpe poderoso!\n")
        inimigo.defender(self.dano)

    def defender(self, dano: int):
        dano_recebido = max(0, dano - int(dano * (self.reducao_dano / 100)))
        self.saude -= dano_recebido

        if self.armadura_nome:
            print(f"{self.nome} bloqueia com {self.armadura_nome}! Sofre {dano_recebido}. Vida: {self.saude}")
        else:
            print(f"{self.nome} sofre {dano_recebido} de dano! Vida: {self.saude}")
    
    def entrar_defesa(self):
        self.bloqueando = True
        print(f"{self.nome} levanta a guarda!")
        
    def defender(self, dano: int):
        bonus_defesa = 10 if self.bloqueando else 0  # bônus ao defender
        defesa_total = self.reducao_dano + bonus_defesa

        dano_recebido = max(0, dano - defesa_total)
        self.saude -= dano_recebido

        if self.armadura_nome:
            print(f"{self.nome} bloqueia com {self.armadura_nome}! Sofre {dano_recebido} de dano! Vida: {self.saude}")
        else:
            print(f"{self.nome} sofre {dano_recebido} de dano! Vida: {self.saude}")

        self.bloqueando = False
