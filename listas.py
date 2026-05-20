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
#jogador1 = input("Quem sera o Jogador 1 (X)? ").strip()
#if jogador1 == "":
#    jogador1 = "Jogador 1"
#
#jogador2 = input("Quem sera o Jogador 2 (O)? ").strip()
#if jogador2 == "":
#    jogador2 = "Jogador 2"
#
#tabuleiro = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
#nome_atual = jogador1
#simbolo_atual = "X"
#jogadas = 0
#jogo_em_andamento = True
#
#while jogo_em_andamento and jogadas < 9:
#    print("\nStatus do Tabuleiro:")
#    print("Linha 1:", tabuleiro[0][0], "|", tabuleiro[0][1], "|", tabuleiro[0][2])
#    print("Linha 2:", tabuleiro[1][0], "|", tabuleiro[1][1], "|", tabuleiro[1][2])
#    print("Linha 3:", tabuleiro[2][0], "|", tabuleiro[2][1], "|", tabuleiro[2][2])
#    
#    print("\nVez de:", nome_atual, "(", simbolo_atual, ")")
#    
#    entrada_valida = False
#    linha = 0
#    coluna = 0
#    
#    while not entrada_valida:
#        txt_linha = input("Escolha a linha (1, 2 ou 3): ")
#        txt_coluna = input("Escolha a coluna (1, 2 ou 3): ")
#        
#        if txt_linha in ["1", "2", "3"] and txt_coluna in ["1", "2", "3"]:
#            linha = int(txt_linha) - 1
#            coluna = int(txt_coluna) - 1
#            
#            if tabuleiro[linha][coluna] == " ":
#                entrada_valida = True
#            else:
#                print("Atencao: Essa posicao ja foi ocupada. Escolha outra.")
#        else:
#            print("Entrada invalida. Escolha apenas numeros de 1 a 3.")
#
#    tabuleiro[linha][coluna] = simbolo_atual
#    jogadas += 1
#    
#    venceu = False
#    for i in range(3):
#        if tabuleiro[i][0] == simbolo_atual and tabuleiro[i][1] == simbolo_atual and tabuleiro[i][2] == simbolo_atual:
#            venceu = True
#        if tabuleiro[0][i] == simbolo_atual and tabuleiro[1][i] == simbolo_atual and tabuleiro[2][i] == simbolo_atual:
#            venceu = True
#    if tabuleiro[0][0] == simbolo_atual and tabuleiro[1][1] == simbolo_atual and tabuleiro[2][2] == simbolo_atual:
#        venceu = True
#    if tabuleiro[0][2] == simbolo_atual and tabuleiro[1][1] == simbolo_atual and tabuleiro[2][0] == simbolo_atual:
#        venceu = True
#        
#    if venceu:
#        print("\nTabuleiro Final:")
#        print("Linha 1:", tabuleiro[0][0], "|", tabuleiro[0][1], "|", tabuleiro[0][2])
#        print("Linha 2:", tabuleiro[1][0], "|", tabuleiro[1][1], "|", tabuleiro[1][2])
#        print("Linha 3:", tabuleiro[2][0], "|", tabuleiro[2][1], "|", tabuleiro[2][2])
#        print("\nParabens,", nome_atual, "! Voce venceu o jogo!")
#        jogo_em_andamento = False
#    else:
#        if simbolo_atual == "X":
#            simbolo_atual = "O"
#            nome_atual = advertiser2
#        else:
#            simbolo_atual = "X"
#            nome_atual = jogador1
#
#if jogadas == 9 and jogo_em_andamento:
#    print("\nTabuleiro Final:")
#    print("Linha 1:", tabuleiro[0][0], "|", tabuleiro[0][1], "|", tabuleiro[0][2])
#    print("Linha 2:", tabuleiro[1][0], "|", tabuleiro[1][1], "|", tabuleiro[1][2])
#    print("Linha 3:", tabuleiro[2][0], "|", tabuleiro[2][1], "|", tabuleiro[2][2])
#    print("\nDeu velha!")
