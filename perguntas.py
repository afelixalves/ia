nome = input("Como te chamas? ")
objetivo = input("Qual é o teu objetivo? ")
#horas = int(input("Quantas horas estudas por semana? "))
while True:
    resposta = input("Quantas horas estudas por semana? ")
    try:
        horas = int(resposta)
        break
    except ValueError:
        print("Isso não é um número. Tenta outra vez.")

print(f"O {nome} estuda {horas}h por semana para ser {objetivo}.")

if horas >= 10:
    print("Ritmo forte.")
else:
    print("Ritmo leve.")