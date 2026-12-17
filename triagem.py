import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

def classificar(texto):
    resposta = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Classifica mensagens de clientes. Responde apenas com JSON válido com as chaves categoria, sentimento e resumo. A categoria deve ser uma de: reclamacao, pedido, elogio, duvida. O sentimento deve ser: positivo, neutro ou negativo. O resumo deve ter no máximo 8 palavras e não repetir a mensagem. Escreve o resumo em português europeu."},
            {"role": "user", "content": texto},
        ],
        response_format={"type": "json_object"},
    )
    return json.loads(resposta.choices[0].message.content)

mensagens = [
    "A encomenda chegou atrasada outra vez.",
    "Obrigado pelo atendimento, foi impecável.",
    "Vocês fazem entregas ao sábado?",
    "Quero alterar a morada de entrega.",
    "O produto avariou ao fim de dois dias.",
]

resultados = []
for mensagem in mensagens:
    dados = classificar(mensagem)
    dados["mensagem"] = mensagem
    resultados.append(dados)
    print(f"{dados['categoria']:12} {dados['sentimento']:9} {dados['resumo']}")

with open("resultados.json", "w", encoding="utf-8") as ficheiro:
    json.dump(resultados, ficheiro, ensure_ascii=False, indent=2)