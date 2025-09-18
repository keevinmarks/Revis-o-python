def somar(a, b):
    print(f"Executando a função somar do módulo: {__name__}");
    return a + b

print(f"O módulo calcuadora.py foi carrgado com o __nome__: {__name__}")

if(__name__ == "__main__"):
    print("O arquivo calculadora.py está sendo executado diretamente.")
    result = somar(5, 3)
    print(f"O resultado do teste é: {result}")