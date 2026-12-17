from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

historico = [
    {"role": "system", "content": "És um tutor de IA. Responde em português europeu, de forma breve."}
]

while True:
    pergunta = input("Tu: ")
    if pergunta.strip().lower() == "fim":
        break

    historico.append({"role": "user", "content": pergunta})

    resposta = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=historico,
    )
    texto = resposta.choices[0].message.content
    historico.append({"role": "assistant", "content": texto})
    print(f"IA: {texto}")