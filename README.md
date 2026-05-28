# Hill Climbing

Atividade de Inteligência Artificial — busca local com Hill Climbing.

---

## O que é

O Hill Climbing é um algoritmo que tenta achar o maior valor de um array sem ver tudo de uma vez. O agente começa numa posição aleatória e só olha pro vizinho da esquerda e da direita. Se algum for maior, ele vai pra lá. Se nenhum for, ele para.

O problema é que ele pode parar num pico que não é o maior do array. Isso se chama ótimo local — e é a limitação principal desse algoritmo.

---

## Como rodar

```bash
python hill_climbing.py
```

Precisa ter Python 3. Cada execução gera um array diferente.

---

## Exemplo de saída

```
lista: [45, 85, 7, 9, 39, 65, 97, 61, 84, 25, 9, 73, 41, 71, 82, 61, 98, 58, 52, 72, 45, 48, 69, 33]
tamanho: 24
inicio na posicao 20 valor: 45

passo 1
lista completa: [45, 85, 7, 9, 39, 65, 97, 61, 84, 25, 9, 73, 41, 71, 82, 61, 98, 58, 52, 72, 45, 48, 69, 33]
posicao: 20 | valor atual: 45
esq: 72 | dir: 48
moveu pra esquerda

passo 2
lista completa: [45, 85, 7, 9, 39, 65, 97, 61, 84, 25, 9, 73, 41, 71, 82, 61, 98, 58, 52, 72, 45, 48, 69, 33]
posicao: 19 | valor atual: 72
esq: 52 | dir: 45
parou aqui, nenhum vizinho melhor

resultado final:
agente parou na posicao 19 com valor 72
maior valor do array: 98 na posicao 16
ficou preso em otimo local, nao achou o maior
diferenca: 26
```

---

## Reflexão

Nesse exemplo o agente começou na posição 20 e foi pra esquerda porque 72 era maior que 45. Mas na posição 19 os dois vizinhos eram menores, então ele parou ali com valor 72. O maior de verdade era 98 na posição 16 — mas tinha um vale no meio e o agente não conseguiu atravessar.

Isso mostra bem por que o Hill Climbing tem limitações: ele é guloso e nunca aceita ir pra baixo, mesmo que valha a pena.

---

## Arquivos

```
hill-climbing/
├── hill_climbing.py
└── README.md
```

Feito por Fernando — Ciência da Computação, UNIMA AFYA, Maceió AL
