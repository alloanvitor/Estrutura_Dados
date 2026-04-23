#CONJUNTO - editável, não ordenada, não permite elementos duplicados e é indexada por chaves (hash).

conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6}

#União de conjuntos - elementos presentes em ambos os conjuntos
uniao = conjunto_a | conjunto_b
print(uniao) #Saída: {1, 2, 3, 4, 5, 6}

#Interseção de conjuntos - elementos presentes em ambos os conjuntos
inter = conjunto_a & conjunto_b
print(inter) #Saída: {3, 4}

#Diferença de conjuntos - elementos presentes em um conjunto, mas não no outro
difer = conjunto_a - conjunto_b
print(difer) #Saída: {1, 2}

#Diferença simétrica - elementos presentes em um conjunto ou no outro, mas não em ambos
difer_sim = conjunto_a ^ conjunto_b
print(difer_sim) #Saída: {1, 2, 5, 6}
