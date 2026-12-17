import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

texto = input("Cola a mensagem do cliente: ")

resposta = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "Classifica mensagens de clientes. Responde apenas com JSON válido com as chaves categoria, sentimento e resumo. A categoria deve ser uma de: reclamacao, pedido, elogio, duvida. O sentimento deve ser: positivo, neutro ou negativo."},
        {"role": "user", "content": texto},
    ],
    response_format={"type": "json_object"},
)

dados = json.loads(resposta.choices[0].message.content)
print(f"Categoria: {dados['categoria']}")
print(f"Sentimento: {dados['sentimento']}")
print(f"Resumo: {dados['resumo']}")