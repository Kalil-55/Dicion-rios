#Para cada aluno, imprima:

#"Aluno: [nome] - Nota: [nota] - Situação: Aprovado" se a nota for maior ou igual a 7.0

#"Aluno: [nome] - Nota: [nota] - Situação: Reprovado" se a nota for menor que 7.0

#💡 Dica: você pode usar for aluno, nota in notas.items(): para percorrer chave e valor do dicionário.

notas = {
    "Ana": 8.5,
    "Bruno": 6.0,
    "Carla": 9.2,
    "Pedro": 4.8,
    "Marcos": 7.0}

for aluno, nota in notas.items():
    if nota >=7:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    print(f"Aluno:{aluno}, Nota:{nota}, Situaçao:{situacao}")

dg = {34, 25, 34, 26, 34, 56}

lista_dg = list(dg)

print(dg)
