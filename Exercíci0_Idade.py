
nome_texto = input("Qual é o seu nome: ")
idade_texto = input("Quantos anos vc tem: ")

try:
    idade_numero = int(idade_texto)
    proxima_idade = idade_numero + 1
    print(f"Olá {nome_texto}, voce fará {proxima_idade} anos no proximo ano! ")

except:
    print("Você digitou uma ou as duas infrormações no campo errado. ")











