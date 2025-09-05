
def sacar (valor: float) -> None: #Blocos em python são definidos por identação de 4 espaços.
    saldo = 1000
    if saldo < valor:
        print("Saldo insuficiente")
    else:
        saldo -= valor
        print(f"Saque de {valor:.2f}")
#Um tab ou 4 espaços são equivalentes para definir blocos de código.

sacar(200)