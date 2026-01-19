nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
nota4 = float(input("Nota 4: "))
nota5 = float(input("Nota 5: "))

# aqui eu pedi a nota de cada aluno para somar a media do tatal de notas dividido pelas quantidades de provas 

soma = nota1 + nota2 + nota3 + nota4 + nota5
media = soma / 5

if media >=5:
    print("APROVADO")
elif media >= 2.5 and media < 5:
    print("recuperação")
else:
    print("reprovado")


