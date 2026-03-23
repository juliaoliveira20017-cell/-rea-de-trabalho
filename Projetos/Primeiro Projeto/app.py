#programa de cáculo de média 
#autor: Julia Antunes

#entrada
nome_aluno=input("Digite o nome do aluno: ")
nota1=float(input("Digite a primeira nota: "))
nota2=float(input("Digite a segunda nota: "))

#processamento
media=(nota1+nota2)/2

#saída
print("A média do aluno", nome_aluno, "é:", media)
if media >= 6:
    print("Situação: aprovado!")
else:
    print("Situação: reprovado!")