numeros = [10, 20, 30, 40, 50]
print("Primeiro:", numeros[0])
print("Terceiro:", numeros[2])
print("Último:", numeros[-1])
print("Quantidade:", len(numeros))

numeros = [7, 12, 5, 18, 3, 20]
print("Todos os elementos:")
for n in numeros:
    print(n)

print("Maiores que 10:")
for n in numeros:
    if n > 10:
        print(n)

numeros = [2, 4, 6, 8, 10, 12, 14, 16]
soma = 0
for n in numeros:
    soma += n
print("Soma:", soma)

notas = [7.5, 8.0, 6.0, 9.5, 5.5]
soma = 0
quantidade = 0
for nota in notas:
    soma += nota
    quantidade += 1
media = soma / quantidade
print(f"Média: {media:.2f}")

numeros = [45, 12, 89, 3, 22, 67]
maior = numeros[0]
menor = numeros[0]
for n in numeros:
    if n > maior:
        maior = n
    if n < menor:
        menor = n
print("Maior:", maior)
print("Menor:", menor)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = 0
impares = 0
for n in numeros:
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1
print("Pares:", pares)
print("Ímpares:", impares)

numeros = [5, 10, 15, 20, 25, 30, 35, 40]
busca = int(input("Digite um número para pesquisar: "))
encontrado = False
for n in numeros:
    if n == busca:
        encontrado = True
        break
if encontrado:
    print("O número está na lista.")
else:
    print("O número não está na lista.")

nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
busca = input("Digite um nome: ")
posicao = -1
for i in range(len(nomes)):
    if nomes[i] == busca:
        posicao = i
        break
if posicao != -1:
    print(f"Encontrado na posição: {posicao}")
else:
    print("Nome não encontrado.")

numeros = []
for i in range(5):
    val = int(input(f"Digite o {i+1}º número: "))
    numeros.append(val)

print("Antes da remoção:", numeros)
remover = int(input("Digite um número para remover: "))
if remover in numeros:
    numeros.remove(remover)
    print("Depois da remoção:", numeros)
else:
    print("O número não existe na lista. Depois:", numeros)

numeros = [18, 5, 12, 3, 20, 7, 9]
print("Original:", numeros)
print("Crescente:", sorted(numeros))
print("Decrescente:", sorted(numeros, reverse=True))

