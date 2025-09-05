#Atividade 1:

# Solicita ao usuário um número inteiro
numero = int(input())

# TODO: Verifique se o número é par ou ímpar e imprima o resultado:

if numero % 2 == 0:
  print("Par")
else:
  print("Ímpar")


#Atividade 2: 

def verificador_ano_bissexto():
    ano = int(input())
    
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print("SIM")
    else:
        print("NÃO")

# TODO: Verifique se o ano é bissexto utilizando uma estrutura de controle condicional, como if/else:

  
verificador_ano_bissexto()

#Atividade 3: 

def conta_vogais(texto):
    # TODO: Defina um conjunto de vogais tanto minúsculas quanto maiúsculas:
    vogal = "aeiouAEIOU"
    # TODO: Inicialize um contador para contar as vogais:
    contador = 0
    
    # Iteramos pelos caracteres da string
    for char in texto:
        # TODO: Verifique se o caractere atual é uma vogal e incremente o valor do contador:
        if char in vogal:
          contador += 1
    
    return contador

# Solicitamos ao usuário que insira uma string
texto = input()

# Chamamos a função conta_vogais e exibimos o resultado
resultado = conta_vogais(texto)
print(f"O número de vogais na string '{texto}' é: {resultado}")