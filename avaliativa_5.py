#Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa 2!

#Variáveis declaradas
c_inicial = float(input("Digite o custo inicial do produto:"))
q = int(input("Digite a quantidade de itens produzidos: "))
dias = int(input("Digite a quantidade de dias de atraso: "))
defeito = float(input("Digite o percentual de defeito (decimal, ex 0.5):"))

#Condicionais primarias para determinar fator de complexidade
if q > 1000 and c_inicial > 5000:
    f_comp = 1.15
else: 
    f_comp = 1.05

#calculo solicitado para verificar custo corrigido    
c_corrigido = c_inicial*f_comp

#condicionais para executar o calculo de custo corrigido conforme as condições impostas pelo programa
if defeito > 0.10 or dias > 5:
    custo_final = c_corrigido*1.25
    print(f"Penalidade alta: 20% de redução no lucro {custo_final:.2f}.")
elif defeito >0.05 and defeito < 0.10 and dias >0:
    custo_final = c_corrigido*1.10
    print(f"Penalidade alta: 10% de redução no lucro {custo_final:.2f}.")
else: 
    custo_final = c_corrigido
    print("Sem penalidade. Custo final apenas com correção.")

#exibição de custo corrigido e custo final
print(f"\nCusto Base Corrigido: R$ {c_corrigido:.2f}")
print(f"Custo Final do Lote: R$ {custo_final:.2f}")


print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")