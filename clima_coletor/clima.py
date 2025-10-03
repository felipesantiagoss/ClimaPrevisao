import requests
from bs4 import BeautifulSoup

def coletar_previsao(cidade: str):
    """
    Coleta previsão do tempo no site Climatempo
    :param cidade: Nome da cidade (ex: 'brasilia-df')
    :return: dicionário com dados coletados
    """

    # Converter cidade para o formato da URL (tudo minúsculo, hífen no lugar de espaço)
    cidade_formatada = cidade.lower().replace(" ", "-")
    url = f"https://www.climatempo.com.br/previsao-do-tempo/cidade/{cidade_formatada}"

    # Faz a requisição
    resposta = requests.get(url)
    if resposta.status_code != 200:
        return {"Erro": f"Não foi possível acessar a cidade '{cidade}'"}

    soup = BeautifulSoup(resposta.text, "html.parser")

    try:
        descricao = soup.find("h1", class_="-gray-dark-2").text.strip()
    except:
        descricao = "Não encontrado"

    try:
        clima_atual = soup.find("span", class_="-bold -gray-dark-2 -font-18 -block").text.strip()
    except:
        clima_atual = "Não encontrado"

    try:
        temp_max = soup.find("span", class_="max-temp").text.strip()
    except:
        temp_max = "Não encontrado"

    try:
        temp_min = soup.find("span", class_="min-temp").text.strip()
    except:
        temp_min = "Não encontrado"

    try:
        umidade = soup.find("span", string="Umidade").find_next("span").text.strip()
    except:
        umidade = "Não encontrado"

    try:
        chuva = soup.find("span", string="Chuva").find_next("span").text.strip()
    except:
        chuva = "Não encontrado"

    return {
        "Cidade": cidade,
        "Clima Atual": clima_atual,
        "Descrição": descricao,
        "Temp. Máxima": temp_max,
        "Temp. Mínima": temp_min,
        "Umidade": umidade,
        "Chance de Chuva": chuva
    }
