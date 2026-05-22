#numeros_aleatorios = [34, 72, 15, 88, 41]
#print("Lista de numeros aleatorios:", numeros_aleatorios)
#
#("\n=== EXERCICIO 2 ===")
#lista_numeros = []
#numero1 = float(input("Digite o 1o numero: "))
#lista_numeros.append(numero1)
#numero2 = float(input("Digite o 2o numero: "))
#lista_numeros.append(numero2)
#numero3 = float(input("Digite o 3o numero: "))
#lista_numeros.append(numero3)
#print("Lista digitada pelo usuario:", lista_numeros)
#
#("\n=== EXERCICIO 3 ===")
#frase = input("Digite uma frase: ")
#lista_palavras = frase.split()
#print("Lista de palavras:", lista_palavras)
#
#print("\n=== EXERCICIO 4 ===")
#numeros_1_10 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#numeros_reversos = numeros_1_10[::-1]
#print("Numeros em ordem reversa:", numeros_reversos)
#
#("\n=== EXERCICIO 5 ===")
#palavras = ["algoritmo", "python", "pbl", "universidade", "computador", "oi"]
#mais_longa = palavras[0]
#mais_curta = palavras[0]
#for p in palavras:
#    if len(p) > len(mais_longa):
#        mais_longa = p
#    if len(p) < len(mais_curta):
#        mais_curta = p
#print("Lista:", palavras)
#print("Palavra mais longa:", mais_longa)
#print("Palavra mais curta:", mais_curta)
#
("\n=== EXERCICIO 6 ===")
#pares = [2, 4, 6, 8, 10]
#impares = [1, 3, 5, 7, 9]
#lista_junta = pares + impares
#print("Pares:", pares)
#print("Impares:", impares)
#print("Listas unidas:", lista_junta)

#("\n=== EXERCICIO 7 ===")
#numeros_1_100 = list(range(1, 101))
#print("Numeros pares de 1 a 100:")
#for numero in numeros_1_100:
#    if numero % 2 == 0:
#        print(numero, end=" ")
#print()
#
("\n=== EXERCICIO 8 ===")
#quadrados = []
#for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
#    quadrados.append(i * i)
#soma_total = 0
#for q in quadrados:
#    soma_total += q
#print("Lista dos quadrados:", quadrados)
#print("Soma dos elementos:", soma_total)
#
#("\n=== EXERCICIO 9 ===")
#alfabeto_embaralhado = ["E", "A", "J", "D", "H", "B", "I", "C", "G", "F"]
#letra_sorteada = "D"
#print("O alfabeto foi embaralhado. Tente adivinhar a posicao da letra", letra_sorteada)
#palpite = int(input("Digite uma posicao de 1 a 10: "))
#if alfabeto_embaralhado[palpite - 1] == letra_sorteada:
#    print(" Voce acertou em cheio.")
#else:
#    posicao_correta = 0
#    for idx in range(10):
#        if alfabeto_embaralhado[idx] == letra_sorteada:
#            posicao_correta = idx + 1
#    print(" voce errou. a letra estava na posicao", posicao_correta)
#
#\n=== EXERCICIO 10  ===")
#j1 = input("nome do jogador X: ")
#j2 = input("nome do jogador O: ")
#
#if j1 == "":
#    j1 = "jogador 1"
#
#if j2 == "":
#    j2 = "jogador 2"
#
#tab = [[" ", " ", " "],
#       [" ", " ", " "],
#       [" ", " ", " "]]
#
#vez = "X"
#nome = j1
#cont = 0
#ganhou = False
#
#while cont < 9 and ganhou == False:
#
#    print("\n", tab[0][0], "|", tab[0][1], "|", tab[0][2])
#    print("---+---+---")
#    print("", tab[1][0], "|", tab[1][1], "|", #tab[1][2])
#    print("---+---+---")
#    print("", tab[2][0], "|", tab[2][1], "|", #tab[2][2])
#
#    print("\nvez de", nome)
#
#    l = int(input("Linha: ")) - 1
#    c = int(input("Coluna: ")) - 1
#
#    if tab[l][c] == " ":
#
#        tab[l][c] = vez
#       cont += 1
#
#        for i in range(3):
#
#            if tab[i][0] == vez and tab[i][1] #== vez and tab[i][2] == vez:
#                ganhou = True
#
#            if tab[0][i] == vez and tab[1][i] #== vez and tab[2][i] == vez:
#                ganhou = True
#
#        if tab[0][0] == vez and tab[1][1] == #vez and tab[2][2] == vez:
#            ganhou = True
#
#        if tab[0][2] == vez and tab[1][1] == #vez and tab[2][0] == vez:
#            ganhou = True
#
#        if ganhou:
#            print("\n", nome, "ganhou")
#
#       else:
#
#            if vez == "X":
#                vez = "O"
#                nome = j2
#            else:
#               vez = "X"
#                nome = j1
#
#    else:
#        print("lugar ocupado")
#
#if ganhou == False:
#j1 = input("Nome do jogador X: ")
#j2 = input("Nome do jogador O: ")
#
#if j1 == "":
#    j1 = "Jogador 1"
#
#if j2 == "":
#    j2 = "Jogador 2"
#
#tab = [[" ", " ", " "],
#       [" ", " ", " "],
#       [" ", " ", " "]]
#
#vez = "X"
#nome = j1
#cont = 0
#ganhou = False
#
#while cont < 9 and ganhou == False:
#
#    print("\n", tab[0][0], "|", tab[0][1], #"|", #tab[0][2])
#    print("---+---+---")
#    print("", tab[1][0], "|", tab[1][1], "|", #tab[1][2])
#    print("---+---+---")
#    print("", tab[2][0], "|", tab[2][1], "|", #tab[2][2])
#
#    print("\nvez de", nome)
#
#    l = int(input("Linha: ")) - 1
#    c = int(input("Coluna: ")) - 1
#
#    if tab[l][c] == " ":
#
#        tab[l][c] = vez
#        cont += 1
#
#        for i in range(3):
#
#            if tab[i][0] == vez and tab[i][1] #== vez and tab[i][2] == vez:
#                ganhou = True
#
#            if tab[0][i] == vez and tab[1][i] #== vez and tab[2][i] == vez:
#               ganhou = True
#
#        if tab[0][0] == vez and tab[1][1] == #vez and tab[2][2] == vez:
#            ganhou = True
#
#        if tab[0][2] == vez and tab[1][1] == #vez and tab[2][0] == vez:
#            ganhou = True
#
#        if ganhou:
#            print("\n", nome, "ganhou")
#
#       else:
#
#            if vez == "X":
#                vez = "O"
#                nome = j2
#            else:
#               vez = "X"
#               nome = j1
#
#    else:
#        print("lugar ocupado")
#
#if ganhou == False:
#    print("\ndeu velha")
