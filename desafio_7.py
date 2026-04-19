numeros = [10, 32, 45, 12, 54]
soma = 0

try:
    for numero in numeros:
        soma += numero
    media = soma / len(numeros)
    print(f"A media dos numeros eh: {media}")
except ZeroDivisionError:
    print("A lista esta vazia, nao eh possivel calcular a media")
except Exception as e:
    print(f"Ocorreu um erro: {e}")
