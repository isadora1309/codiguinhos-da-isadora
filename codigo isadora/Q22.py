from datetime import datetime


def verificar_estoque(lotes, data_referencia, pedidos):

    retiradas = []
    recusados = []

    for pedido in pedidos:

        produto = pedido["produto"]
        quantidade = pedido["quantidade"]

        existe = False

        for lote in lotes:
            if lote["produto"] == produto:
                existe = True

        if not existe:
            recusados.append([produto, "Produto inexistente"])
            continue

        disponiveis = []

        for lote in lotes:

            validade = datetime.strptime(
                lote["validade"], "%Y-%m-%d"
            )

            if (lote["produto"] == produto
                    and validade >= data_referencia
                    and lote["saldo"] > 0):

                disponiveis.append(lote)

        disponiveis.sort(
            key=lambda lote: (lote["validade"], lote["codigo"])
        )

        total = 0

        for lote in disponiveis:
            total += lote["saldo"]

        if total < quantidade:

            recusados.append([produto, "Saldo insuficiente"])

        else:

            falta = quantidade

            for lote in disponiveis:

                if falta > 0:

                    retirada = min(lote["saldo"], falta)

                    lote["saldo"] -= retirada
                    falta -= retirada

                    retiradas.append([lote["codigo"], retirada])

    return retiradas, recusados


lotes = []

quantidade_lotes = int(input("Quantidade de lotes: "))

for i in range(quantidade_lotes):

    print(f"\nLote {i + 1}")

    codigo = input("Codigo do lote: ")
    produto = input("Codigo do produto: ")
    validade = input("Validade (AAAA-MM-DD): ")
    saldo = int(input("Saldo: "))

    lote = {
        "codigo": codigo,
        "produto": produto,
        "validade": validade,
        "saldo": saldo
    }

    lotes.append(lote)


data_texto = input("\nData de referencia (AAAA-MM-DD): ")

data_referencia = datetime.strptime(
    data_texto, "%Y-%m-%d"
)


pedidos = []

quantidade_pedidos = int(input("\nQuantidade de pedidos: "))

for i in range(quantidade_pedidos):

    print(f"\nPedido {i + 1}")

    produto = input("Codigo do produto: ")
    quantidade = int(input("Quantidade desejada: "))

    pedido = {
        "produto": produto,
        "quantidade": quantidade
    }

    pedidos.append(pedido)


retiradas, recusados = verificar_estoque(
    lotes, data_referencia, pedidos
)


print("\nRETIRADAS DOS LOTES")

for retirada in retiradas:
    print("Lote:", retirada[0], "- Quantidade:", retirada[1])


print("\nSALDOS FINAIS")

for lote in lotes:
    print("Lote:", lote["codigo"], "- Saldo:", lote["saldo"])


print("\nLOTES VENCIDOS")

for lote in lotes:

    validade = datetime.strptime(
        lote["validade"], "%Y-%m-%d"
    )

    if validade < data_referencia:
        print("Lote:", lote["codigo"])


print("\nPEDIDOS RECUSADOS")

for pedido in recusados:
    print("Produto:", pedido[0], "- Motivo:", pedido[1])