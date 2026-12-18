# Especialista em IA — em progresso

Repositório do meu percurso para me tornar especialista em IA: produtos e
aplicações com IA, automação de processos nas empresas e machine learning —
incluindo, no futuro, formação na área.

## Projeto principal: triagem automática de mensagens

Sistema que classifica mensagens de clientes em **reclamação, pedido, elogio
ou dúvida**, com sentimento (positivo, neutro ou negativo) e um resumo curto
em português europeu. Usa um LLM via API Groq com saída estruturada em JSON,
e está exposto como serviço web FastAPI.

### Como funciona

- `classificador_llm.py` — lógica partilhada: chama o modelo
  (`openai/gpt-oss-120b`) e devolve a classificação em JSON validado.
- `api.py` — API FastAPI com validação de entrada (texto de 1 a 2000
  caracteres; texto vazio é rejeitado com código 422).
- `triagem.py` — processa uma lista de mensagens em lote e guarda os
  resultados em `resultados.json`.
- `avaliacao.py` — mede a precisão do classificador com casos rotulados.
- `test_api.py` — testes automáticos da API (pytest), com o classificador
  substituído por um falso para não depender da Groq.
- `.github/workflows/testes.yml` — integração contínua: o GitHub Actions
  corre os testes a cada push.

### Avaliação

Precisão medida: **16/16 casos de teste (100%)**, incluindo casos ambíguos
e mistos. É uma amostra pequena — serve como primeira medição, não como
garantia de desempenho em produção.

### Como correr

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Cria um ficheiro .env na raiz (nunca o envies para o GitHub) com a tua
chave da Groq:
GROQ_API_KEY=a-tua-chave
Arranca a API:
python -m uvicorn api:app --reload
Abre http://127.0.0.1:8000/docs e testa o POST /classificar:
{ "texto": "A encomenda chegou atrasada outra vez." }
Resposta:
{
  "categoria": "reclamacao",
  "sentimento": "negativo",
  "resumo": "Encomenda ainda não entregue"
}
Corre os testes:
python -m pytest -v