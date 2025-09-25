def resultado(nota1, nota2):
    media = (nota1 + nota2) / 2

    if media >= 6:
        return "Aprovado"
    elif 3 <= media < 6:
        return "Exame"
    else:
        return "Reprovado"


nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
print("Resultado:", resultado(nota1, nota2))