# Nao programei isso, pois noa entendi o que o programa exigia

valores = list(map(int, input().split()))
A = valores[0]
posicao = 1
while valores[posicao] <= 0:
    posicao += 1
N = valores[posicao]
soma = 0
for i in range(N):
    soma += A + i

print(soma)