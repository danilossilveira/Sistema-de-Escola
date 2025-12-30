from Pessoa import Pessoa
class Professor(Pessoa):
    def __init__(self, nome, idade, matricula, disciplina):
        super().__init__(nome, idade, matricula)
        self.disciplina = disciplina
