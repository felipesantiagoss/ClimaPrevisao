from clima import coletar_previsao

if __name__ == "__main__":
    cidade = input("Digite a cidade (ex: brasilia-df, sao-paulo-sp): ")

    dados = coletar_previsao(cidade)

    print("\n=== Previsão do Tempo ===")
    for chave, valor in dados.items():
        print(f"{chave}: {valor}")
