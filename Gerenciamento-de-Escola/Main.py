import os
import random
from Aluno import Aluno
from Professor import Professor
from Curso import Curso

class Main(Aluno, Professor, Curso):
    lista_aluno = [{'Nome' : 'Danilo Silveira', 'Idade' : 19, 'Matricula' : 6950164985},
                   {'Nome' : 'Pedro Eduardo', 'Idade' : 18, 'Matricula' : 5601785927}]

    lista_professor = []

    lista_curso = []


def cabecario(titulo):
    os.system('cls')
    print(titulo)
    
    

def voltar_menu():
    input('ENTER para voltar para o menu')
    os.system('cls')
    menu()    

def adicionar_aluno():
    cabecario('Adicionando aluno')
    nome_aluno = input('Qual nome do estudante que quer adicionar?\n')
    for aluno in Main.lista_aluno:
        if nome_aluno != aluno['Nome']:
            idade = input('Idade:\n')
            matricula = random.randint(1000000001, 9999999998)
            dados ={'Nome' : nome_aluno, 'Idade' : idade, 'Matricula' : matricula}
            Main.lista_aluno.append(dados)
            print('Estudante cadastrado!')
            break
        else:
            print('Este aluno já está cadastrado!')
            break

    voltar_menu()           

def listar_alunos():
    cabecario('Listando todos alunos')
    
    for alunos in Main.lista_aluno:
        nome = alunos['Nome']
        idade = alunos['Idade']
        matricula = alunos['Matricula']
        print(f'Nome: {nome} \nIdade: {idade} \nMatrícula: {matricula}\n')
    voltar_menu()
def remover_aluno():
    cabecario('Removendo aluno')
    aluno = input('Qual aluno quer remover?')
    for alunos in Main.lista_aluno:
        if aluno == alunos:
            Main.lista_aluno.remove(alunos)
            print(f'O Aluno {alunos['Nome']} foi removido')
            break
        else:
            print('Aluno não encontrado')
    voltar_menu()        

def buscar_um_aluno():
    cabecario('Buscando um aluno')
    aluno = input('Qual aluno você busca?')
    for alunos in Main.lista_aluno:
        if aluno == alunos:
            nome = alunos['Nome']
            idade = alunos['Idade']
            matricula = alunos['Matricula']
            print(f'Nome: {nome}\nIdade: {idade}\nMatrícula: {matricula}')
            break
        else:
            print('Aluno não matriculado')
            break
    voltar_menu()        

#--------------------------------------


def adicionar_professor():
    cabecario('Adicionando professor')
    for professor in Main.lista_professor:

def listar_professores():
    pass

def remover_professor():
    pass

def buscar_um_professor():
    pass

#--------------------------------------

def adicionar_curso():
    pass

def listar_cursos():
    pass

def remover_curso():
    pass

def buscar_um_curso():
    pass

#--------------------------------------

def menu():
    escolha = int(input('''
1- matricular aluno
2- Listar alunos matriculado
3- Desmatricular aluno
4- Buscar um aluno                                                                        
'''))
    if escolha == 1:
        adicionar_aluno()
    elif escolha == 2:
        listar_alunos()
    elif escolha == 3:
        remover_aluno()    
    elif escolha == 4:
        buscar_um_aluno()        

def main():
    menu()
if __name__ == '__main__':
    main()