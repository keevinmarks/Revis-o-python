mensagem = "Mensagem do print()"

print(mensagem)
print("Aula de python")

# nome = "Kevin"
# sobrenome = "Marques da Silva"
# print(nome, " - ", sobrenome)

# nome = input("Qual é o seu nome: ")
# msg = "Olá " + nome + " Bem vindo ao curso de python"
# print(msg)

# print("Mensagem 1")
# print("Mensagem 2", end='') #Não faz quebra de linha
# print("Mensagem 3")


nome = "kevin"
idade = 20

msg = "O nome: {0}, Idade: {1}".format(nome,idade)
print(msg)

msg1 = f"O nome: {nome}, A idade: {idade}"
print(msg1)

valor = 3.145434332
print(f"O valor é \'{valor:.2f}\'") #Valor formatando as casas decimais, letras de escape (\t, \n)


