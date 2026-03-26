import csv

with open("D:\Python\pythondb.csv", "r") as arquivo:
    leitor = csv.reader(arquivo)

    next(leitor)

    for linha in leitor:
        print(linha)
        nome = linha[0]
        print(nome)