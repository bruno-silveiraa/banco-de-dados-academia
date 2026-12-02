class TreinoExercicio:
    # Tabela associativa (N:M entre Treino e Exercicio) com atributos proprios
    # Chave primaria composta: (idTreino, idExercicio)
    def __init__(self, idTreino, idExercicio, series, repeticoes):
        self.idTreino = idTreino
        self.idExercicio = idExercicio
        self.series = series
        self.repeticoes = repeticoes

    def __str__(self):
        return (f"Treino {self.idTreino} / Exercicio {self.idExercicio}: "
                f"{self.series}x{self.repeticoes}")