usuario = int(input("Boas vindas, digite 1 se você for cliente ou 2 se for gerente: ")) 
#Aqui criamos uma variável para o input do usuário, convertendo o valor para inteiro


match usuario: #utilizando match case (estrutura semelhante ao switch case de outras linguagens, mas com a diferença de condicionar o valor da variável no case)
    case 1: 
        saldo = 100.50
        print(f"Seu saldo é de R$ {saldo:.2f}")
        sacar = float(input("Digite o valor que deseja sacar: "))
        if sacar > saldo: #utilizando if dentro do case, validando se o valor a ser sacado é maior que o saldo
            print("Saldo insuficiente.")
        else: #utilizando else para o caso do if ser falso
            saldo -= sacar
            print(f"Saque realizado com sucesso. Seu novo saldo é de R$ {saldo:.2f}")
    case 2:
        print("Bem vindo gerente.")
        inserir_Saldo = float(input("Digite o valor que deseja inserir no caixa: "))
        print(f"Valor de R$ {inserir_Saldo:.2f} inserido com sucesso no caixa.")
    case _: #utilizando _ para o caso de nenhuma das opções anteriores ser válida (semelhante ao default do switch case de outras linguagens)
        print("Opção inválida.")

# Um adendo que além do if, else e match case, o Python também possui o elif (else if) que pode ser utilizado para validar múltiplas condições.
# O ideal é: caso tenha três condições, utilizar o if, elif e else. Caso tenha mais de três condições, utilizar o match case.

# Exemplo de if, else e elif
nota = float(input("Digite sua nota (0-10): "))
if nota >= 6:
    print("Aprovado")
elif nota == 5:
    print("Recuperação")
else:
    print("Reprovado")

# Existe também a coisa feia chamada if alinhado, que é quando você tenta colocar vários if's na mesma linha.

# if ternário
nota = float(input("Digite sua nota (0-10): "))
status = "Aprovado" if nota >= 6 else "Reprovado" # funciona da seguinte forma: variável = valor_se_verdadeiro if condição else valor_se_falso
print(f"Status: {status}")