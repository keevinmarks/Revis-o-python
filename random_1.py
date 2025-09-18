import random
num = []

for c in range(5):
    num.append(random.randint(0, 50))
print(num)

# valor = random.random()
# print(f"{valor*100:.2f}")
# print(f"{round(valor* 100, 1)}")

# valor = random.uniform(1, 100)
# print(f"{round(valor, 2)}")

#Escolher um número aleatório:
numList = [21,324,23423,23423,4,242,4,23,42,3,42,3,4,23]
# numChoice = random.choice(numList)
# print(f"Número escolhido: {numChoice}")

#Escolher n números aleatórios:
# numSample = random.sample(numList, 3)
# print(f"Números escolhidos: {numSample}")

#Embaralhar lista:
print(f"Lista original: {numList}")
listShu = random.shuffle(numList)
print(f"Lista embaralhada: {numList}")