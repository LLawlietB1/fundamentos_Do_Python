# Estrutura for
valor_textual = input("Digite uma palavra: ") #Aqui criamos uma variável para o input do usuário, que por padrão é uma string
vogal = "AEIOU"

for letra in valor_textual.upper(): #Aqui utilizamos o for para percorrer cada letra da variável valor_textual, convertendo todas as letras para maiúsculas com o método upper()
    if letra in vogal: #Aqui utilizamos o if para validar se a letra atual está dentro da string vogal
        print(f"{letra} é uma vogal.") #Se a condição for verdadeira, imprimimos que a letra é uma vogal
    elif letra == " ": #Aqui utilizamos o elif para validar se a letra atual é um espaço em branco
        print("Espaço em branco.")
    else:
        print(f"{letra} é uma consoante.") #Se a condição for falsa, imprimimos que a letra é uma consoante
else: 
    print("Fim do loop.") #O else do for é executado quando o loop termina normalmente, sem interrupções por break


# Em python temos também o loop for com a função range()
for numero in range(0, 6, 2): #Aqui utilizamos o for com a função range() para gerar uma sequência de números de 1 a 5
    print(numero) #Imprimimos cada número gerado pelo range()


# Estrutura while
opcao = -1 

while opcao != 0:
    opcao = int(input("[1] Sacar \n[2] Extrato \n[0] Sair \n:"))
    if opcao == 1: 
        saque = int(input("Quanto gostaria de sacar?: "))
        print(f"Saque de {saque} realizado com sucesso! ")
        break
    elif opcao == 2: 
        extrato = 1000
        print(f"Seu extrato é: {extrato}")
else:
    print("Obrigado pelo acesso!")