def avaliar_ritmo(horas):
    if horas >= 10:
        return "ritmo forte"
    elif horas >= 5:
        return "ritmo moderado"
    return "ritmo caracol"


def mensagem_objetivo(nome, horas):
    ritmo = avaliar_ritmo(horas)
    return f"O {nome} tem {ritmo}."


perfil = {
    "nome": "Super Alex",
    "objetivo": "especialista em IA",
    "horas_semana": 12,
    "sentimento": "cheio de força",
    "ativo": True,
    "nivel": "a começar",
}

projetos = [
    {"nome": "classificador de textos", "estado": "por fazer"},
    {"nome": "chatbot com documentos", "estado": "por fazer"},
    {"nome": "workshop de IA", "estado": "ideia"},
    {"nome": "especialista de IA", "estado": "em progresso"},
]

print(mensagem_objetivo(perfil["nome"], perfil["horas_semana"]))
print(f"O {perfil['nome']} está {perfil['sentimento']} e quer ser {perfil['objetivo']}.")

for projeto in projetos:
    print(f"{projeto['nome']} — {projeto['estado']}")