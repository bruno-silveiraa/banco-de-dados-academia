class Plano:
    def __init__(self, nome, valor, duracao, planocol, idPlano=None):
        self.idPlano = idPlano
        self.nome = nome
        self.valor = valor
        self.duracao = duracao
        self.planocol = planocol

    def __str__(self):
        return f"[{self.idPlano}] {self.nome} - R$ {self.valor} ({self.duracao})"