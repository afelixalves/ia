import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def classificar(texto):
    client = Groq()
    resposta = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Classifica mensagens de clientes. Responde apenas com JSON válido com as chaves categoria, sentimento e resumo. A categoria deve ser uma de: reclamacao, pedido, elogio, duvida. O sentimento deve ser: positivo, neutro ou negativo. O resumo deve ter no máximo 8 palavras, não repetir a mensagem e ser escrito em português europeu."},
            {"role": "user", "content": texto},
        ],
        response_format={"type": "json_object"},
    )
    return json.loads(resposta.choices[0].message.content)