import json
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

def classificar(texto):
    resposta = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Classifica mensagens de clientes. Responde apenas com JSON válido com as chaves categoria, sentimento e resumo. A categoria deve ser uma de: reclamacao, pedido, elogio, duvida. O sentimento deve ser: positivo, neutro ou negativo. O resumo deve ter no máximo 8 palavras, não repetir a mensagem e ser escrito em português europeu."},
            {"role": "user", "content": texto},
        ],
        response_format={"type": "json_object"},
    )
    return json.loads(resposta.choices[0].message.content)

casos = [
    {"mensagem": "A encomenda chegou atrasada outra vez.", "esperado": "reclamacao"},
    {"mensagem": "O produto avariou ao fim de dois dias.", "esperado": "reclamacao"},
    {"mensagem": "Obrigado pelo atendimento, foi impecável.", "esperado": "elogio"},
    {"mensagem": "Parabéns, gostei muito do resultado.", "esperado": "elogio"},
    {"mensagem": "Vocês fazem entregas ao sábado?", "esperado": "duvida"},
    {"mensagem": "Como é que isto funciona?", "esperado": "duvida"},
    {"mensagem": "Quero alterar a morada de entrega.", "esperado": "pedido"},
    {"mensagem": "Podem enviar-me a fatura?", "esperado": "pedido"},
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