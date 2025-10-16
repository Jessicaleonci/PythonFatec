#Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa 2!

#Variáveis declaradas
p = float(input("Digite o valor de investimento (R$):"))
prazo = int(input("Digite o tempo de investimento (meses):"))

#condicionais para cada valor e tempo obter um resultado diferente
if prazo < 6:
    taxa_juros = 0.005
elif prazo > 6 and prazo < 12: 
    taxa_juros = 0.008
else:
    taxa_juros = 0.012
    

#calculo para que eu consiga definir meu rendimento total
rendimento = p*prazo*taxa_juros

#saida de dados com resultados
print("\nResultado do Investimento")
print(f"Taxa de juros mensal aplicada: {taxa_juros * 100:.2f}%")
print(f"Rendimento total obtido: R$ {rendimento:.2f}")

print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")