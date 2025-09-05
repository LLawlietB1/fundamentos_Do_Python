nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
# if, else
if idade < 18:
    print(f"{nome}, você é menor de idade.")
else:
    print(f"{nome}, você é maior de idade.")



dia = int(input("Digite o dia do seu nascimento (1-31): "))
mes = int(input("Digite o mês do seu nascimento (1-12): "))
ano = int(input("Digite o ano do seu nascimento (ex: 1990): "))
# utilizando sep para formatar a saída
print(dia, mes, ano, sep="/")


