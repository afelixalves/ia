from fastapi.testclient import TestClient
import api

client = TestClient(api.app)

def test_inicio():
    resposta = client.get("/")
    assert resposta.status_code == 200
    assert resposta.json() == {"estado": "a funcionar"}

def test_classificar(monkeypatch):
    def classificar_falso(texto):
        return {"categoria": "elogio", "sentimento": "positivo", "resumo": "Cliente satisfeito"}

    monkeypatch.setattr(api, "classificar", classificar_falso)
    resposta = client.post("/classificar", json={"texto": "Adorei o serviço."})
    assert resposta.status_code == 200
    assert resposta.json()["categoria"] == "elogio"

def test_texto_vazio_e_rejeitado():
    resposta = client.post("/classificar", json={"texto": ""})
    assert resposta.status_code == 422