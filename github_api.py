import requests

url = "https://api.github.com/users/afelixalves"
dados = requests.get(url).json()

print(dados["login"])
print(dados["public_repos"])
print(dados["followers"])