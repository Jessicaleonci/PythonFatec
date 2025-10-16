#Nome: Jéssica Leoncio
#RA: 0220482522036
#atividade avaliativa 2!

#Variavel declarada
glicose = float(input("Digite o valor de sua glicose em jejum:"))

#traço para separar resultado (estética)
print("-------------------------------------")

#condicionais para que o programa me exiba se sou diabética ou não!
if glicose < 100: 
    print(f"Sua glicose é de {glicose:.2f}mg/dl: Glicemia normal.")
elif glicose > 100 and glicose < 125:
    print (f"Sua glicose é de {glicose:.2}mg/dl: Pré-diabetes, risco moderado.")
else: 
    print (f"Sua glicose é de {glicose:.2f}mg/dl: Diabetes, Nivel alto!")


print("------------------------------------------\n Jéssica Leoncio, RA 0220482522036!")