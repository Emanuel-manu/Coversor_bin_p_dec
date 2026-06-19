#função para converter binário em decimal
def binpdec(bina):
    """Essa função retorna o valor em decimal atravéz da proporção 2**j,
    onde j representa a posição de um número '1' contado da direita para
    esquerda"""
    value = 0
    for j in range(len(bina)):
        if list(reversed(bina))[j] == "1":
            value += 2**j
    return value

#variavies que representão o estado da converção
mudado = False #o número foi alterado
binario = True #o número é um binário

#apresentação
print("Este aplicativo permite que um número em binário seja tranformado em decimal")

#input para receber um código binário
while True:
    binario = True
    num_bin = str(input("Escreva um código de 8 digitos em binário (use apenas 0 e 1) ")).strip()

    for i in list(num_bin):
        if i not in ("1","0"):
            binario = False
            break
    if binario == True:
        try:
            for j in list(num_bin):
                if len(num_bin) > 8:
                    num_bin = num_bin.removeprefix(j)
                    mudado = True
                elif len(num_bin) == 8 and mudado == True:
                    print(f"reduzimos seu código até 8 casa {num_bin}")
                    break

            print(binpdec(num_bin))
        except ValueError:
            print("Por favor, use apenas '1' ou '0'")
    else:
        print("Por favor, use apenas '1' ou '0'")
