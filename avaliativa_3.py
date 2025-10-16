#Nome: Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa 2!

#Declaração das variáveis 
peso = float(input("Digite o peso da sua encomenda (kg): "))
distancia_entrega = float(input("Digite a distância da sua entrega (km):"))

#calculo para que eu possa obter a soma total do meus custo de entrega
custo = (peso * 1.5) + (distancia_entrega * 0.25)

#condicionais para que eu possa verificar em quais condições pagarei taxa, receberei desconto ou materei o valor conforme sem adicional.
if custo > 200:
    desconto = (custo * 10) / 100
    valor = custo - desconto
    print(f"Você ganhou um desconto de 10%, total de:{valor:.2f}")
elif custo >= 50 and custo < 200:
    print("Sua entrega não possui desconto.")
else:
    valor_entrega = custo + 5
    print(f"Sua entrega possui taxa de R$5,00 e ficará num total de: R${valor_entrega:.2f}")


print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")