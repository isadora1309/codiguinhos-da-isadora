arquivo = open("nomes.txt", "w")

arquivo.write("Maria\n")
arquivo.write("Joao\n")
arquivo.write("Pedro\n")

arquivo.close()

arquivo = open("nomes.txt", "r")

print(arquivo.read())

arquivo.close()