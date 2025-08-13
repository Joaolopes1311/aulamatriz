# matriz = []
# for i in range(3):
#     linha =[]
#     for j in range(5):
#         n = int(input('Número: '))
#         linha.append(n)
#     matriz.append(linha)
# print(matriz)


# exercicio 2
# matriz = []
# for i in range(3):  # 3 linhas
#    linha = []
#    for j in range(4):  # 4 colunas
#        valor = int(input(f"Digite o valor para posição [{i}][{j}]: "))
#        linha.append(valor)
#    matriz.append(linha)

# print("\nMatriz original:")
# for linha in matriz:
#    for valor in linha:
#        print(f"{valor:5}", end="")
#    print()

# for i in range(3):
#    for j in range(4):
#        if matriz[i][j] > 100:
#            matriz[i][j] = 0

# print("\nMatriz modificada (valores > 100 viraram 0):")
# for linha in matriz:
#    for valor in linha:
#        print(f"{valor:5}", end="")
#    print()



# exercicio 3

# import random
# matriz = []
# for i in range(5):
#     linha =[]
#     for j in range(5):
#         n = random.randint(1,100)
#         linha.append(n)
#     matriz.append(linha)
# print(matriz)


# matriz =[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# soma= 0
# for i in range(len(matriz)):
#     soma += matriz[i][i]
# print ("soma da diagonal principal:", soma)


# exercicio 4

# import random
# matriz = []
# for i in range(5):
#     linha =[]
#     for j in range(5):
#         n = random.randint(1,100)
#         linha.append(n)
#     matriz.append(linha)
# print(matriz)

# menor = matriz[0][0]
# for linha in matriz:
#     for elemento in linha:
#         if elemento < menor:
#             menor = elemento
# print ("\nMenor elemento da matriz:", menor)

# exercicio 5 

# matriz = []
# for i in range(5):
#     linha =[]
#     for j in range(4):
#         n = int(input('Número: '))
#         linha.append(n)
#     matriz.append(linha)
# print(matriz)

# valor = int(input("Digite o número que deseja buscar na matriz: "))

# posicoes = []
# for i, linha in enumerate(matriz):
#     for j, elemento in enumerate(linha):
#         if elemento == valor:
#             posicoes.append((i, j))

# if posicoes:
#     print(f"O valor {valor} foi encontrado nas seguintes posições (linha, coluna):")
#     for i, j in posicoes:
#         print(f"  → Linha {i}, Coluna {j}")
# else:
#     print(f"O valor {valor} não foi encontrado na matriz.")





