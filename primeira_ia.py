from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

resposta = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "És um tutor de IA. Responde em português europeu, de forma breve."},
        {"role": "user", "content": "Explica em duas frases o que faz um especialista em IA."},
    ],
)

print(resposta.choices[0].message.content)