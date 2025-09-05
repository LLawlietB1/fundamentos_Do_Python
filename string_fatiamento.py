#Métodos de strings: 
texto = "AvEsTruZ aZuL"

print(texto.upper()) #Upper faz a conversão do texto em maiusculo 
print(texto.lower()) #Lower faz a conversão do texto em minusculo
print(texto.title()) #Title faz o primeiro caractere ficar maiusculo.

texto2 = "          arara           "

print(texto2.strip()) #Remove os espaços em branco do começo e do fim da string.
print(texto2.lstrip()) #Remove os espaços em branco somente do começo da string(antes de seu inicio)
print(texto2.rstrip()) #Remove os espaços em branco somente do final da string(após seu fim)


texto3 = "Python"
print(texto3.center(14,"-")) #Método center receberá dois argumentos sendo o número de caracteres e o que ficará antes e depois dele, centralizando o texto.


print('.'.join(texto3)) #Insere o caracter selecionado no inicio e o inclui entre cada letra da string. Resultado: P.y.t.h.o.n


# Interpolação de variáveis: 

nome = "Lucas"
idade = 24
profissao = "Analista Desenvolvedor Junior"
linguagem = "Python"
saldo = 20.3765445678
pessoa = {"nome": "Lucas", "profissao": "Dev Junior"} #Uso de dicionário em python, será melhor explicado posteriormente.

print("Utilizando o método de % valor:\n"+"Nome: %s Idade: %d\n\n" %(nome,idade))
print("Utilizando o método format de valores:\n"+"Nome: {} Idade: {}\n\n".format(nome,idade))
print("Utilizando o método format de valores com indice numerado:\n"+"Nome: {0} Idade: {1} Nome novamente: {0}\n\n".format(nome,idade))
print("Utilizando o método format de valores com indice de variaveis:\n"+"Nome: {nome} Idade: {idade} idade novamente: {idade}\n\n".format(nome = nome,idade = idade))
print("Utilizando o método format de valores com dicionário:\n"+"Nome: {nome} profissão: {profissao}\n\n".format(**pessoa))
print("Utilizando o método de f string:\n"+f"Nome: {nome} Idade: {idade} Saldo: {saldo}\n\n")
print("Utilizando o método de f string com redução de casa decimal:\n"+f"Nome: {nome} Idade: {idade} Saldo: {saldo:.2f}")


#Fatiamento de string: 
name = "Lucas Nogueira Fernandes de Souza"

print(len(name)) #função usada para saber quantos caracteres tem em uma string

print(name[0])
print(name[:5])
print(name[:14])
print(name[6:])
print(name[6:14])
print(name[6:14:2]) #Dentro do [] é pego o inicio, o final e o step(de quanto em quanto será pego)
print(name[:])
print(name[::-1]) #Nesse exemplo, ele pega o valor inicial e final da string em si, e lê de trás para frente.S  


# String multiplas linhas(ou string tripla):

supermensagem = '''
Tudo nesse queridissimo texto será uma super mensagem
posso dar espaços
posso fazer o que bem entender aqui dentro
escrever o quão longe quiser
:D 
''' 
menu = """
=== Menu ===

    1 - Comprar
    2 - Vender
    3 - Cadastrar
    4 - Logar

    ==================
    Obrigado por usar o sistema
"""

print(supermensagem)
print(f"Modelinho de Menu: {menu} ")
