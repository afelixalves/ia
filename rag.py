from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documentos = [
    "Os clientes podem devolver produtos no prazo de 30 dias, com fatura e embalagem original.",
    "O horário de apoio ao cliente é de segunda a sexta, das 9h às 18h.",
    "As encomendas são entregues em 2 a 4 dias úteis em Portugal continental.",
    "A garantia dos equipamentos é de 3 anos e cobre defeitos de fabrico.",
    "Para alterar a morada de entrega, contacte o apoio antes da expedição.",
]

pergunta = "qual é o prazo para devolver um produto?"

vetorizador = TfidfVectorizer()
vetores = vetorizador.fit_transform(documentos + [pergunta])

semelhancas = cosine_similarity(vetores[-1], vetores[:-1])[0]

ordenados = sorted(enumerate(semelhancas), key=lambda par: par[1], reverse=True)

for indice, pontuacao in ordenados[:2]:
    print(f"{pontuacao:.3f}  {documentos[indice]}")

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

contexto = "\n".join(documentos[indice] for indice, _ in ordenados[:2])

cliente = Groq()
resposta = cliente.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": (
                "Responde em português europeu, de forma curta, usando apenas "
                "a informação do contexto. Se o contexto não tiver a resposta, "
                "diz apenas: Não tenho essa informação nos documentos."
            ),
        },
        {
            "role": "user",
            "content": f"Contexto:\n{contexto}\n\nPergunta: {pergunta}",
        },
    ],
)

print("\nResposta:", resposta.choices[0].message.content)