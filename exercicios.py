#ex1
par_impar = lambda x: f'o número {x} é par' if x % 2 == 0 else f'o número {x} é impar'
print(par_impar(1))
 
#ex2
precos1= [100.0, 250.0, 39.90]
print(list(map(lambda x: x*0.9, precos1)))
 
#desafio
descontos1 = [0.1, 0.2, 0.05]
precos = 100
descontos = 0.1
 
def preco_descontado(p, d):
    return p * (1-d)
 
print(f'Com {descontos * 100}% de desconto meu preco {precos} será de {preco_descontado(precos, descontos)}')
 
precos_descontados = list(map(preco_descontado, precos1, descontos1))
print(precos1)
print(precos_descontados)
 
print(list(map(lambda p, d: p * (1-d), precos1, descontos1)))
 
# #ex4
nomes = ['ana', 'bruno', 'carla']
 
def para_maiuscula(str):
    return str.upper()
 
print(list(map( para_maiuscula, nomes)))
 
print(list(map(lambda x: x.upper(), nomes)))
 
def soma(n:int,m:int)->int:
    return n+m
print(soma(4,8))

import functools as f
numeros = [7,67,80,99,4,0]
total = f.reduce(soma,numeros)
print(total)

# # ex5
def multiplica(m,n):
    return m*n
numerando = [2,3,4,5]
total = f.reduce(multiplica,numerando)
print(total)

# ex6
numeras = [15,23,5,44,2]
print(f.reduce((lambda x,y: x if x>y else y),numeras))