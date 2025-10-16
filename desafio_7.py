#Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa 2!

#Variáveis declaradas
pureza = float(input("Digite a porcentagem de pureza do lote (%):"))
massa_total =  float(input("Digite a quantidade de kg do lote:"))
taxa_contaminacao = float(input("Digite a taxa de contaminação (%):"))
#Calculo para fator de desempenho, verificar pureza e qualidade
fd = (pureza*100) - (taxa_contaminacao*50)
#condicional para encontrar o preço base por kg e ser determinante nas condicionais seguintes
if massa_total > 1000:
    p_base = 10.00
else:
    p_base = 12.50
#condicionais para verificar se o produto vai ser vendido com desconto, se foi avariado, se esta aceitavel ou se é o top de linha
if fd > 90 and pureza > 0.98:
    classificacao = "PREMIUM (Venda Imediata)"
    P_final = p_base * 1.50 
elif 70 <= fd <= 90 and taxa_contaminacao < 0.05:
    classificacao = "PADRÃO (Venda Normal)"
    P_final = p_base * 1.10 
elif fd < 70 or pureza < 0.90:
    classificacao = "REPROVADO (Descarte ou Re-processamento)"
    P_final = p_base * 0.25  
else:
    classificacao = "ACEITÁVEL (Margem Mínima)"
    P_final = p_base * 0.90  
#calculo dos valores e preço final de lote
Preco_Total_Final = P_final * massa_total
# Exibição dos resultados pedidos conforme o programa pede
print(f"\nPreço Base por kg: R$ {p_base:.2f}")
print(f"Classificação: {classificacao}")
print(f"Preço Final por kg: R$ {P_final:.2f}")
print(f"Preço Final Total do Lote: R$ {Preco_Total_Final:.2f}")

print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")