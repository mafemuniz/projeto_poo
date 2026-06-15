class Professor:
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina

    def lancar_nota(self):
        print(f"O professor {self.nome} lançou uma nota na disciplina {self.disciplina}.")


# Exemplo de uso
prof1 = Professor("Carlos", "Matemática")
prof1.lancar_nota()