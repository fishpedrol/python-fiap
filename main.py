# #Lambda
# função anonima (pequena - de uma linha- função inline)
# não fazer tudo com lambda, fica ilegivel o codigo
 
def dobro(n:int) -> int:
 
    """
    calcula o dobro de um numero
 
    :param n: numero inteiro
    :returm dobro: numero n dobrado
    """
    return n * 2
 
print(dobro(4))
 
 
#transformando em lambda:
#estrutura --> lambda <argumentosparametros> : <expressao de retorno
#lambda sempre precisa ter um return
ldobro = lambda n: n* 2
print(ldobro(76))
 
#uso mais comum:
print((lambda n: n * 2 (67))) #lambda entre parenteses dentro do próprio print
 
#lambda com condicional (if embutido)
 
def maior(x:int, y:int)->int:
    if x > y:
        return x
    else:
        return y
 
print(maior(1,2))
 
#transformando em lambda
#não é o mais comum
lmaior =lambda x,y: x if x > y else y
print(lmaior(4,5))
 
#uso mais comum
print((lambda x, y: x if x>y else y))(x=6, y=8)
 
#usar print de lambda é permitido, mas cuidado, pode dar ruim
 
#lmenor = lambda x: , y:print(x) if x<y else print(y)
#lmenor(43,2)
 
#a melhor solução:
#lmenor2 = lambda x: , y: \
#    f'entre {x} e {y} o numero menor é {x}'\
#   if x<y else\
#    f'entre {x} e {y} o numero menor é {y}'
#print(lmenor2(8,23))
 
#Map é uma funcionalidade do py que permite aplicar
#ua funcao em todos os elementos de uma colecao
 
def dobro(n:int)->int:
    return n*2
numeros = [7,67,12,-23,4,0]
 
#da maneira roots
dobrados = []
for n in numeros:
    dobrados.append(dobro(n))
 
print(numeros)
print(dobrados)
 
#com map
#sintaxe: map(funcao, colecao/iteravel)
dobrados2 = print(list(map(dobro, numeros)))
 
#sem print direto:
dobradinha = list(map(dobrados,numeros))
print(dobradinha)
 
 
#tentando mesclar o lambda e map
print(f'\n')
 
nova_lista = map(lambda x: n*2, numeros)
print(list(nova_lista))