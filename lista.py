def tres_maiores(lista):
    maiores = [float('-inf'), float('-inf'), float('-inf')]  # menores possíveis valores

    for numero in lista:
        if numero > maiores[0]:
            maiores[2] = maiores[1]
            maiores[1] = maiores[0]
            maiores[0] = numero
        elif numero > maiores[1]:
            maiores[2] = maiores[1]
            maiores[1] = numero
        elif numero > maiores[2]:
            maiores[2] = numero

    return maiores
