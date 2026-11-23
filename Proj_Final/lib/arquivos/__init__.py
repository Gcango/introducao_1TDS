from Curso_em_video.Proj_Final.lib.Interface import *

def arquivosExiste(nome):
    try:
        a = open(nome, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivos(nome):
    try:
        a = open(nome, 'wt+')
        a.close()
    except:
        print('Houve eu ERRO na criação do arquivo!')
    else:
        print(f"Arquivos {nome} criado com sucesso!")

def lerArquivos(nome):
    try:
        a = open(nome, 'rt')
    except:
        print('Erro ao ler o arquivo!')
    else:
        cabeçalho('PESSOAS CADASTRADAS')
        for linha in a:
            dado = linha.split(';')
            dado[1] = dado[1].replace('\n','')
            print(f'{dado[0]:<30}{dado[1]:>3} anos')
    finally:
        a.close()


def cadastrar(arq, nome='desconhecido', idade=0):
    try:
        a = open(arq, 'at')
    except:
        print("HOuvr um ERRO na abertura do arquivio!")
    else:
        try:
            a.write(f'{nome};{idade}\n')
        except:
            print("Houve um Erro na hora de escrever os dados!")
        else:
            print(f"Novo registro de {nome} adicionado")
            a.close()
