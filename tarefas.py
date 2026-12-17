try:
    with open("tarefas.txt", "r", encoding="utf-8") as ficheiro:
        tarefas = [linha.strip() for linha in ficheiro if linha.strip()]
except FileNotFoundError:
    tarefas = []

while True:
    tarefa = input("Nova tarefa (ou fim): ")
    if tarefa.strip().lower() == "fim":
        break
    tarefas.append(tarefa.strip())

for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero}. {tarefa}")

with open("tarefas.txt", "w", encoding="utf-8") as ficheiro:
    for tarefa in tarefas:
        ficheiro.write(tarefa + "\n")