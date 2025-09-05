x = 10
y = 15
z = 10

#Operador lógico AND (E)
and_result = (x >= y) and (x <= z) # True and True -> True
print(f"Resultado do AND: {and_result}")

#Operador lógico OR (OU) 
or_result = (x >= y) or (x <= z) # False or True
print(f"Resultado do OR: {or_result}")

#Operador lógico NOT (NÃO) 
not_result = not(x <= y) # not(True) -> False
print(f"Resultado do NOT: {not_result}")

#Combinação de operadores lógicos 
complex_result = (x <= y and x > z) or not(x == y)
print(f"Resultado da combinação: {complex_result}")

#operadores de identidade (is e is not)
a = [1, 2, 3]
b = a

print (a is b)  
print (a is not b) 

#operadores de associação (in e not in)
hardware = ["placa mãe", "processador", "memória RAM"] # Se atentar pois valores minúsculos e maiúsculos são diferentes
print("placa mãe" in hardware)  
print("windows 11" in hardware)  
print("Memória RAM" not in hardware) 



