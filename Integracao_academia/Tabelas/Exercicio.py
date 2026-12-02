class Exercicio:
    def __init__(self, nome, grupoMuscular, idExercicio=None):
        self.idExercicio = idExercicio
        self.nome = nome
        self.grupoMuscular = grupoMuscular

    def __str__(self):
        return f"[{self.idExercicio}] {self.nome} ({self.grupoMuscular})"