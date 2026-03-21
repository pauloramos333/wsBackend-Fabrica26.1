import requests

def buscar_jogos_externos():
    url = "https://www.freetogame.com/api/games"

    try:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
        return dados[:12]
    except requests.RequestException:
        return []