def organizar_atividades(capacidades, atividades):

    agenda = [[], [], [], [], [], [], []]
    usados = [0, 0, 0, 0, 0, 0, 0]

    atividades = sorted(
        atividades,
        key=lambda atividade: atividade["prazo"]
    )

    def buscar(posicao):

        if posicao == len(atividades):
            return True

        atividade = atividades[posicao]

        for dia in range(atividade["prazo"]):

            if usados[dia] + atividade["duracao"] <= capacidades[dia]:

                agenda[dia].append(atividade)
                usados[dia] += atividade["duracao"]

                if buscar(posicao + 1):
                    return True

                usados[dia] -= atividade["duracao"]
                agenda[dia].pop()

        return False

    if buscar(0):
        return agenda
    else:
        return None


capacidades = []

print("Digite a capacidade de cada dia:")

for dia in range(7):
    capacidade = int(input(f"Dia {dia + 1}: "))
    capacidades.append(capacidade)

quantidade = int(input("Quantidade de atividades: "))

atividades = []

for i in range(quantidade):

    identificador = input("Identificador: ")
    nome = input("Nome: ")
    duracao = int(input("Duracao em minutos: "))
    prazo = int(input("Prazo (1 a 7): "))

    atividade = {
        "id": identificador,
        "nome": nome,
        "duracao": duracao,
        "prazo": prazo
    }

    atividades.append(atividade)


resultado = organizar_atividades(capacidades, atividades)

if resultado is not None:

    print("\nAGENDA ORGANIZADA")

    for dia in range(7):

        print(f"\nDia {dia + 1}:")

        if len(resultado[dia]) == 0:
            print("Nenhuma atividade.")

        else:
            for atividade in resultado[dia]:
                print(
                    atividade["nome"],
                    "-",
                    atividade["duracao"],
                    "minutos"
                )

else:
    print("Nao existe uma distribuicao possivel.")