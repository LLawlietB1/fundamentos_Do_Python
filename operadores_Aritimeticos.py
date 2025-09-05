
x1 = int(input("Digite o primeiro número: "))
x2 = int(input("Digite o segundo número: "))
##Operador de soma: +
soma = x1 + x2
##Operador de subtração: -
subtracao = x1 - x2
##Operador de multiplicação: *
multiplicacao = x1 * x2
##Operador de divisão: /
divisao = x1 / x2
##Operador de exponenciação: **
exponenciacao = x1 ** x2
##Operador de módulo: %
modulo = x1 % x2
valor = int(input("Calculadora !\n 1 para soma\n 2 para subtração\n 3 para multiplicação\n 4 para divisão\n 5 para exponenciação\n 6 para módulo\nEscolha uma opção: "))

#Usando o match case (disponível a partir do Python 3.10)
match valor:
    case 1:
        print(f"A soma entre {x1} e {x2} é {soma}")
    case 2:
        print(f"A subtração entre {x1} e {x2} é {subtracao}")
    case 3:
        print(f"A multiplicação entre {x1} e {x2} é {multiplicacao}")
    case 4:
        print(f"A divisão entre {x1} e {x2} é {divisao}")
    case 5:
        print(f"A exponenciação entre {x1} e {x2} é {exponenciacao}")
    case 6:
        print(f"O módulo entre {x1} e {x2} é {modulo}")
    case _:
        print("Opção inválida!")    

#Usando operadores de igualdade
igualdade = (x1 == x2)
diferente = (x1 != x2)
maior = (x1 > x2)
maior_igual = (x1 >= x2)
menor = (x1 < x2)
menor_igual = (x1 <= x2)
print(f"Igualdade: {igualdade}\nDiferente: {diferente}\nMaior: {maior}\nMaior ou igual: {maior_igual}\nMenor: {menor}\nMenor ou igual: {menor_igual}")

## Operadores de atribuição composta
saldo = 1000
print(f"Seu saldo atual é: {saldo}")
saldo += int(input("Digite o valor do depósito: "))
print(f"Seu saldo atual é: {saldo}")
saldo -= int(input("Digite o valor do saque: "))
print(f"Seu saldo atual é: {saldo}")
saldo *= int(input("Digite o valor do investimento (multiplicador): "))
print(f"Seu saldo atual é: {saldo}")
saldo /= int(input("Digite o valor do divisor: "))
print(f"Seu saldo atual é: {saldo}")
saldo **= int(input("Digite o valor do expoente: "))
print(f"Seu saldo atual é: {saldo}")

