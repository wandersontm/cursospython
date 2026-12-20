from cores import *

mensagem_inicial()

# def fatorial(num =1):
#     f =1
#     for c in range(num, 0, -1):
#         f *= c
#     return f

# n = int(input(f'Digite um número: '))
# print(f'O fatorial de {n} é igual a {fatorial(n)} ')

# f1 = fatorial(5)
# f2 = fatorial(4)
# f3 = fatorial()
# print(f'Os resultados são {f1}, {f2} e {f3}.')


# def par(n=0):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
#
#
# num = int(input(f'Digite um número: '))
# if par(num):
#     print(f'É par!')
# else:
#     print(f'Não é par!')


# desafio 101
# crie um programa que tenha uma função chamada voto() que vai receber como parametro o ano de nascimento de uma
# pessoa, retornando um valor literal indicando se uma pessoa tem voto NEGADO, OPCIONAL ou OBRIGATÓRIO nas eleições.



# desafio 102
# crie um programa que tenha uma função fatorial() que receba dois parâmetros: o primeiro que indique o número a calcular
# e o outro chamado show, que será um valor logico(opcional) indicando se será mostrado ou não na tela o processo de
# cálculo do fatorial.



# desafio 103
# crie um programa que tenha uma função chamada ficha(), que receba dois parâmetros opcionais: o nome de um jogador
# e quantos gols ele marcou.
# O programa deverá ser capaz de mostrar a ficha do jogador, mesmo que algum dado não tenha sido informado corretamente.



# desafio 104
# crie um programa que tenha a função leiaInt(), que vai funcionar de forma semelhante à função input() do Python,
# só que fazendo a validação para aceitar apenas um valor numérico. Ex: n= leiaInt('Digite um n')



# desafio 105
# faça um programa que tenha a função notas() que pode receber várias notas de alunos e vai retornar um dicionário
# com as seguintes informações:
# quantidade de notas
# a maior nota
# a menor nota
# a média da turma
# a situação (opcional)
# adicione também as docstrings da função.


# notas(*n, sit=false)
#   -> função para analisar notas e situações de vários alunos.
#   :param n: uma ou mais notas e situações de vários alunos.
#   :param sit: valor opcional, indicando se deve ou não adicionar a situação
#   :return: dicionário com várias informações sobre a situação da turma.



# desafio 106
# faça um mini sistema que utilize o interactive help do python. o usuario vai digitar o comando e o manual vai aparecer.
# quando o usuário digitar a palavra "FIM", o programa se encerrará. OBS: use cores.


mensagem_fim()