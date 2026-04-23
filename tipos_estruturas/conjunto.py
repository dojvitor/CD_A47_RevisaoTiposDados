# CONJUNTO

conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6}

# UNIÃO (juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print(uniao)

# INTERSECÇÃO (JUNTAS ELEMENTOS EM COMUM)
inter = conjunto_a & conjunto_b
print(inter)

# DIFERENÇA DOS CONJUNTOS QUE ESTÃO NO CONJUNTO_A, MAS NÃO ESTÃO NO CONJUNTO_B
difer = conjunto_a - conjunto_b
print(difer)

# DIFERENÇA SIMÉTRICA (ELEMENTOS QUE SE ESTÃO EM AMBOS, NÃO SÃO EXIBIDOS)
difer_sim = conjunto_a ^ conjunto_b
print(difer_sim)