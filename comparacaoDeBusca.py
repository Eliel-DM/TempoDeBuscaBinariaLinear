import time

lista = list(range(1, 10001))
alvo = 10000

# a) Busca Linear
def busca_linear(arr, x):
    for i in range(len(arr)):
        if arr[i] == x:
            return i
    return -1

# b) Busca Binária
def busca_binaria(arr, x):
    inicio = 0
    fim = len(arr) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if arr[meio] == x:
            return meio
        elif arr[meio] < x:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1

# c) Medição de tempo
inicio_tempo = time.perf_counter()
busca_linear(lista, alvo)
fim_tempo = time.perf_counter()
tempo_linear = (fim_tempo - inicio_tempo) * 1000 # Converter para milissegundos

inicio_tempo = time.perf_counter()
busca_binaria(lista, alvo)
fim_tempo = time.perf_counter()
tempo_binaria = (fim_tempo - inicio_tempo) * 1000 # Converter para milissegundos

print(f"Tempo Busca Linear: {tempo_linear:.6f} ms")
print(f"Tempo Busca Binária: {tempo_binaria:.6f} ms")