soma = 0

for numero in range(10):
    if numero % 2 == 0:
        continue
    else:
        soma += numero

print(soma)