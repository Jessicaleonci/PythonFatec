#Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa 2!

#Variáveis declaradas
r_investimento = float(input("Digite o retorno do investimento (%):"))
r_livre = float(input("Digite o valor da taxa de risco (%):"))
sigma = float(input("Digite o valor do desvio padrão (%):"))

#calculo para as taxas de investimento dividido pelo desvio
sharp = (r_investimento - r_livre)/sigma
#calculo apenas das taxas
spread = r_investimento - r_livre
#condicionais que vão verificar minhas taxas e dar o resultado se são positivos ou não
if sharp > 1.5 and spread > 0.05:
    classificacao = "Investimento Excelente: Alta performance ajustada ao risco."
elif (0.5 <= sharp <= 1.5) or spread > 0.02:
    classificacao = "Investimento Bom: Risco e retorno moderados."
elif sharp < 0.5 and r_investimento >0: 
    classificacao = "Investimento Aceitável: Retorno positivo, mas risco alto para o ganho"
else:
    print("Investimento Ruim: Não recomendado.")
#valor impresso pelo programa das taxas após o calculo
print(f"\nSharp Ratio: {sharp:.2f}")
print(classificacao)

print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")