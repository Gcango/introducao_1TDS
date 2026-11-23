from Curso_em_video.Proj_Final.lib.Interface import *
from Curso_em_video.Proj_Final.lib.arquivos import *
from time import sleep

arq = 'cursoemvideo.txt'

if not arquivosExiste(arq):
    criarArquivos(arq)

while True:
    resp = menu(['Ver pessoas cadastradas', 'Cadastrar novas pessoas', 'Sair do Sistema'])
    if resp == 1:
        #opcao de listar um conteudo de um arquivo
        lerArquivos(arq)
    elif resp == 2:
        #Cadastrar pessoas
        cabeçalho('NOVO CADASTRO')
        nome = input("Nome:")
        idade = leiaInt('Idade:')
        cadastrar(arq, nome, idade)
    elif resp == 3:
        print('Saindo do sistema...Até logo')
        break
    else:
        print('\033[31mErro! Digita uma opção valida!\033[m')
    sleep(2)

