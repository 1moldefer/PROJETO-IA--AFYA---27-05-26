import random

n = random.randint(15, 30)
lista = []
for i in range(n):
    lista.append(random.randint(0, 100))

inicio = random.randint(0, n-1)
pos = inicio

print("lista:", lista)
print("tamanho:", n)
print("inicio na posicao", pos, "valor:", lista[pos])
print()

step = 0
while True:
    step += 1
    v_atual = lista[pos]

    if pos == 0:
        v_esq = -1
    else:
        v_esq = lista[pos-1]

    if pos == n-1:
        v_dir = -1
    else:
        v_dir = lista[pos+1]

    print("passo", step)
    print("lista completa:", lista)
    print("posicao:", pos, "| valor atual:", v_atual)
    print("esq:", v_esq, "| dir:", v_dir)

    if v_esq > v_atual and v_esq >= v_dir:
        pos = pos - 1
        print("moveu pra esquerda")
    elif v_dir > v_atual:
        pos = pos + 1
        print("moveu pra direita")
    else:
        print("parou aqui, nenhum vizinho melhor")
        break
    print()

print()
print("resultado final:")
print("agente parou na posicao", pos, "com valor", lista[pos])
maior = max(lista)
print("maior valor do array:", maior, "na posicao", lista.index(maior))

if lista[pos] == maior:
    print("achou o maximo global")
else:
    print("ficou preso em otimo local, nao achou o maior")
    print("diferenca:", maior - lista[pos])
