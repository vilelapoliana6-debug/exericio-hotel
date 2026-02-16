# EXERCÍCIO:ANDARES DO HOTEL (EXCeto O 13º) EM ORDEM DECRESCENTE

# 1. FOR
print("--- Utilizando FOR ---")
for i in range(20, 0, -1):
    if i != 13:
        print(f"{i}º andar")

# 2. WHILE
print("\n--- Utilizando WHILE ---")
contador = 20
while contador >= 1:
    if contador != 13:
        print(f"{contador}º andar")
    contador -= 1

# 3. WHILE TRUE (DO-WHILE)
print("\n--- Utilizando WHILE TRUE ---")
andar_atual = 20
while True:
    if andar_atual != 13:
        print(f"{andar_atual}º andar")
    andar_atual -= 1
    if andar_atual < 1:
        break
