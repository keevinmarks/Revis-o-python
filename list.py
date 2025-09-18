lista = []
tupla = ()
dicionario = {}

#Exemplo:
# listaFrutas = ["Banana", "Caju", "Abacaxi", "Laranja"]
# tuplaFrutas = ("Banana", "Caju", "Abacaxi", "Laranja")
# dicionarioFruta = {"nome": "Laranja", "Cor": "Laranja", "Sabor": "Alaranjado" }

# print(listaFrutas)
# print(tuplaFrutas)
# print(dicionarioFruta.keys)

#Soma de listas
# n1 = [1,2,4,2,1,3]
# n2 = [3,4,21,3,4,5]

# valores = n1 + n2
# print(valores)
# print(valores[-1])

# print(valores[2:3])

# print(len(valores))
# print(sorted(valores, reverse=True))
# print(sum(valores))
# print(max(valores))
# print(min(valores))

# valores.append(256)
# print(valores)
# valores.pop(3)
# print(valores)
# valores.insert(2, 3124)
# print(valores)

# print(5 in valores) #Verificar se um número existe na lista

# planetas = ["Mercurio", "Marte", "Terra", "Sartuno", "Urano", "Netuno"]

# for planeta in planetas:
#     print(planeta)

bebidas = []
for i in range(1,6):
    bebida = input(f"Nome da {i}° bebida: ")
    bebidas.append(bebida)
for bebida in sorted(bebidas):
    print(bebida)