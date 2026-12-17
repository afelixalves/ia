from fastapi import FastAPI
from pydantic import BaseModel, Field
from classificador_llm import classificar

app = FastAPI(title="Triagem de mensagens com IA")

class Mensagem(BaseModel):
    texto: str = Field(min_length=1, max_length=2000)

@app.get("/")
def inicio():
    return {"estado": "a funcionar"}

@app.post("/classificar")
def classificar_mensagem(mensagem: Mensagem):
    return classificar(mensagem.texto)