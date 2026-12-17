import json
import time
from dotenv import load_dotenv
from groq import Groq
from classificador_llm import classificar

load_dotenv()
client = Groq()

casos = [
    {"mensagem": "A encomenda chegou atrasada outra vez.", "esperado": "reclamacao"},
    {"mensagem": "O produto avariou ao fim de dois dias.", "esperado": "reclamacao"},
    {"mensagem": "Obrigado pelo atendimento, foi impecável.", "esperado": "elogio"},
    {"mensagem": "Parabéns, gostei muito do resultado.", "esperado": "elogio"},
    {"mensagem": "Vocês fazem entregas ao sábado?", "esperado": "duvida"},
    {"mensagem": "Como é que isto funciona?", "esperado": "duvida"},
    {"mensagem": "Quero alterar a morada de entrega.", "esperado": "pedido"},
    {"mensagem": "Podem enviar-me a fatura?", "esperado": "pedido"},
    {"mensagem": "Adorei o produto, mas a entrega demorou uma semana.", "esperado": "reclamacao"},
    {"mensagem": "Podem dizer-me quando volta o stock?", "esperado": "duvida"},
    {"mensagem": "Preciso da fatura para a contabilidade, por favor.", "esperado": "pedido"},
    {"mensagem": "Não consigo entrar na minha conta.", "esperado": "reclamacao"},
    {"mensagem": "Obrigado, mas ainda falta um artigo na caixa.", "esperado": "reclamacao"},
    {"mensagem": "Têm este modelo em azul?", "esperado": "duvida"},
    {"mensagem": "Quero cancelar a encomenda 123.", "esperado": "pedido"},
    {"mensagem": "Finalmente chegou, estava a ver que não!", "esperado": "elogio"},
]

acertos = 0
relatorio = []

for caso in casos:
    dados = classificar(caso["mensagem"])
    certo = dados["categoria"] == caso["esperado"]
    if certo:
        acertos += 1
    marca = "OK  " if certo else "ERRO"
    print(f"{marca} esperado={caso['esperado']:12} obtido={dados['categoria']:12} {caso['mensagem']}")
    relatorio.append({**caso, "obtido": dados["categoria"], "certo": certo})
    time.sleep(6)

precisao = acertos / len(casos) * 100
print(f"\nPrecisão: {acertos}/{len(casos)} = {precisao:.0f}%")

with open("avaliacao.json", "w", encoding="utf-8") as ficheiro:
    json.dump(relatorio, ficheiro, ensure_ascii=False, indent=2)