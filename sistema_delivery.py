"""Você está desenvolvendo um sistema para uma empresa de delivery. O valor da taxa de entrega depende da distância até o cliente e se o pedido foi feito em um dia de chuva.

As regras são:

Para entregas até 5 km, a taxa é R$ 5,00.
Entre 5 e 10 km, a taxa é R$ 8,00.
Acima de 10 km, a taxa é R$ 10,00.
Se estiver chovendo, acrescenta R$ 2,00 à taxa padrão.
"""

print("Seja bem vindo ao sistema de taxação de entregas: ")

km = int(input("Digite aqui a distância em km que o entregador percorrerá: "))
chuva = input("Está chovendo? (s/n): ").lower()

if chuva == "s" or chuva == "sim":
    chuva = True
else:
    chuva = False

if km < 5 and chuva == False:
    taxa = 5
elif km < 5 and chuva == True:
    taxa = 7
elif km >= 5 and km < 10 and chuva == False:
    taxa = 8
elif km >= 5 and km < 10 and chuva == True:
    taxa = 10
elif km >= 10 and chuva == False:
    taxa = 10
elif km >= 10 and chuva == True:
    taxa = 12

print (f"o entregador ira percorrer a distancia de {km} km e o valor do frete ficara R${taxa}.")
