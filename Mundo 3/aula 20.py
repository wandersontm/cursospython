from cores import *

mensagem_inicial()


# def soma(a, b):
#     print(f'A = {a} e B = {b}')
#     s = a + b
#     print(f'A soma A + B = {s}')
#
#
# #programa principal
# soma(4, 5)

# def contador(*num):
#     for valor in num:
#         print(f'{valor} ', end='')
#     print('FIM!')
#
# contador(2, 1, 7)
# contador(8, 0)
# contador(4, 4, 7, 6, 2)
# print()


# def contador(*num):
#     tam = len(num)
#     print(f'Recebi os valores {num} e são ao todos {tam} números')
#
# contador(2, 1, 7)
# contador(8, 0)
# contador(4, 4, 7, 6, 2)
# print()


# def dobra(lst):
#     pos = 0
#     while pos < len(lst):
#         lst[pos] *= 2
#         pos += 1
#
# valores = [6, 3, 9, 1, 0, 2]
# dobra(valores)
# print(valores)
# print(len(valores))


# def soma(* valores):
#     s = 0
#     for num in valores:
#         s += num
#     print(f'Somando os valores {valores}, temos {s}.')
#
# soma(5, 2)
# soma(2, 9, 4)



# desafio 96
# Faça um programa que tenha uma função chamada area(), que receba as dimensões de um terreno retangular (largura e
# comprimento) e mostre a area do terreno.

# def area(larg, comp):
#     a = larg * comp
#     print(f'A area de um terreno de {larg} por {comp} é igual a {a}m²')
#
#
# print(f'Controle de terrenos')
# print('-' * 30)
# l = float(input(f'Largura (m): '))
# c = float(input(f'Comprimento (m): '))
#
# area(l, c)



# desafio 97
# Faça um programa que tenha uma função chamada escreva(), que receba um texto qualquer como parametro e mostre uma
# mensagem com tamanho adaptável.

# def escreva(txt):
#     tam = len(txt)+4
#     print('-'*tam)
#     print(f'  {txt}')
#     print('-'*tam)
#
#
# escreva(input(f'Digite uma frase: '))



# desafio 98
# faça um programa que tenha uma função chamada contador(), que receba três parâmetros: inicio, fim e passo e realize a
# contagem. Seu programa tem que realizar três contagens através da função criada:
# a) De 1 até 10, de 1 em 1
# b) De 10 até 0, de 2 em 2
# c) uma contagem personalizada.

# from time import sleep
# def contador(inicio, fim, passo):
#     if passo == 0:
#         passo = 1
#     if passo < 0:
#         passo = passo * −1
#
#     print(f'~=' * 20)
#     print(f' {BRANCO_UNDERLINE}Contagem{LIMPA} de {AZUL}{inicio}{LIMPA} até {AZUL}{fim}{LIMPA} de {passo} em {passo}')
#     sleep(1)
#     if inicio < fim:
#         for c in range(inicio, fim+ 1, passo):
#             print(f'{c}', end=' ')
#             sleep(0.4)
#     else:
#         for c in range(inicio, fim - 1, -passo):
#             print(f'{c}', end=' ')
#             sleep(0.4)
#     print()
#
#
# # contador(1, 10, 1)
# # contador(10, 0, 2)
#
#
# print(f'~=' * 20)
# print('Agora é sua vez: ')
# ini = int(input('Inicio: '))
# fi = int(input('Fim: '))
# pas = int(input('Passo: '))
#
# contador(ini, fi, pas)



# desafio 99
# faça um programa que tenha uma função chamada maior(), que receba vários parâmetros com valores inteiros.
# Seu programa tem que analisar todos os valores e dizer qual deles é o maior.

# from time import sleep
#
#
# def maior(* valores):
#     count = high = 0
#     print(f'~=' * 20)
#     print(f'Analisando os valores...')
#     for v in valores:
#         print(f'{v},', end=' ')
#         sleep(0.4)
#
#         if count == 0:
#             high = v
#         else:
#             if v > high:
#                 high = v
#         count += 1
#
#     print(f' Foram informados {len(valores)} valores ao todos.')
#     print(f'O maior valor informado foi {high}.')
#
#
#
#
# maior(1, 2, 3, 4, 5)
# maior(2,9,4,5,7,1)
# maior(2,3,4,5,6)
# maior(6)
# maior()



# desafio 100
# faça um programa que tenha uma lista chamada números e duas funções chamadas sorteia() e somapar(). A primeira função
# vai sortear 5 números e vai colocá-los dentro da lista e a segunda vai mostrar a soma entre todos os valores pares
# sorteados pela função anterior.

from random import randint
numeros = list()
segunda = list()
from time import sleep

def sorteia(lista):
    print(f'Sorteando 5 valores da lista: ', end='')
    for c in range(0, 5):
        lista.append(randint(1, 10))
        print(f' {lista[c]}', end='')
        sleep(0.4)

    print('.')

def somapar(lista):
    sompar = 0
    print(f'Somando os valores pares da lista (', end='')
    for c in lista:
        if c % 2 == 0:
            sompar += c

    for c in range(0, 5):
        print(f' {lista[c]}', end='')
    print(f' ), temos {sompar}.')


sorteia(numeros)
somapar(numeros)

sorteia(segunda)
somapar(segunda)


mensagem_fim()
