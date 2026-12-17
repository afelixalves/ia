import os
from dotenv import load_dotenv

load_dotenv()
nome = os.getenv("NOME")
print(f"Olá, {nome}!")