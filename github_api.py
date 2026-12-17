import json
import urllib.request

url = "https://api.github.com/users/afelixalves"
pedido = urllib.request.Request(url, headers={"User-Agent": "ia"})
with urllib.request.urlopen(pedido) as resposta:
    dados = json.loads(resposta.read().decode("utf-8"))

print(dados["login"])
print(dados["public_repos"])
print(dados["followers"])