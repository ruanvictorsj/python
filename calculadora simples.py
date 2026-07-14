numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

print("Escolha a operação:")
print("1 - Soma")
print("2 - Multiplicação")
print("3 - Divisão")
print("4 - Subtração")

operacao = input("Digite o número da operação desejada: ")

if operacao == "1":
    resultado = numero1 + numero2
    print("Resultado:", resultado)

elif operacao == "2":
    resultado = numero1 * numero2
    print("Resultado:", resultado)

elif operacao == "3":
    if numero2 != 0:
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:
        print("Erro: divisão por zero.")

elif operacao == "4":
    resultado = numero1 - numero2
    print("Resultado:", resultado)

else:
    print("Opção inválida!")