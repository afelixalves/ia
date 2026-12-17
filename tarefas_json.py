import json

tarefas = [
    {"nome": "Estudar Python", "feita": False},
    {"nome": "Beber água", "feita": True},
]

with open("tarefas.json", "w", encoding="utf-8") as ficheiro:
    json.dump(tarefas, ficheiro, ensure_ascii=False, indent=2)

with open("tarefas.json", "r", encoding="utf-8") as ficheiro:
    carregadas = json.load(ficheiro)

for tarefa in carregadas:
    marca = "x" if tarefa["feita"] else " "
    print(f"[{marca}] {tarefa['nome']}")