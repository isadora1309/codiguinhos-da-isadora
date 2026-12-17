while True:
    try:
        numero = int(input("Digite um numero inteiro: "))
        break
    except ValueError:
        print("Digite apenas numeros inteiros!")

print("Numero aceito:", numero)