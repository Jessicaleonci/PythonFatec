#Nome: Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa!

#Variável declarada
preço_custo = float(input("Digite o preço de custo do produto: "))
preço_venda = float(input("Digite o preço de venda do produto:"))

#Calculo para identificar a minha margem e meu lucro quanto ao produto!
lucro = preço_venda - preço_custo
margem = (lucro/preço_custo)*100

#condicionais onde preciso verificar se a margem de lucro sustenta meu valor de venda para o produto!
if margem > 30: 
    print(f"Margem de {margem: .2f}% excelente!")
elif margem > 10 and margem < 30:
    print (f"Margem de {margem: .2f}% satisfatória")
else:
    print(f"Margem de {margem: .2f}% baixa, avaliar preço de venda!")

print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")