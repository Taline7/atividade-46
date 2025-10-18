# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.
notas = []
while True:
    nota_recebida = float(input("Digite sua nota: "))
    notas.append(nota_recebida)
    if input("Continuar? (s/n): ").lower() != 's':
        break

print(f"Média: {sum(notas)/len(notas):.2f}")
print(f"Total de notas: {len(notas)}")

