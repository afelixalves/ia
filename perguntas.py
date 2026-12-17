nome = input("Como te chamas? ")
objetivo = input("Qual é o teu objetivo? ")
horas = int(input("Quantas horas estudas por semana? "))

print(f"O {nome} estuda {horas}h por semana para ser {objetivo}.")

if horas >= 10:
    print("Ritmo forte.")
else:
    print("Ritmo leve.")