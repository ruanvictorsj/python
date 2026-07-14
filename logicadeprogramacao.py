# Desafio

trabalho_terca = False
trabalho_quinta = False
'''
- se, terça e quinta for concluído = tv de 50 + sorvete
- se, somente um dos dias for concluído = tv de 32 + sorvete
- se nenhum dos dias for concluído = mais saúde
'''

tv_50 = trabalho_terca and trabalho_quinta
sorvete = trabalho_terca or trabalho_quinta
tv_32 = trabalho_terca != trabalho_quinta
mais_saude = not not sorvete

print("Concluiu somente um dia?", tv_32)
print("Concluiu terca e quinta?", tv_50)
print("Ganhou sorvete?", sorvete)
print("Comprei a televisao de 50?", trabalho_terca and trabalho_quinta)
print("Comprei a televisao de 32?", trabalho_terca != trabalho_quinta)


print("-------------------------------------------------------------------")


# Desafio mais prático

trabalho_terca = True
trabalho_quinta = True
'''
- se, terça e quinta for concluído = tv de 50 + sorvete
- se, somente um dos dias for concluído = tv de 32 + sorvete
- se nenhum dos dias for concluído = mais saúde
'''

tv_50 = trabalho_terca and trabalho_quinta
sorvete = trabalho_terca or trabalho_quinta
tv_32 = trabalho_terca != trabalho_quinta
mais_saude = not sorvete

print("TV de 50: {}, TV de 32: {}, Sorvete: {}, Mais saude: {}".
format(tv_50, tv_32, sorvete, mais_saude))

print("-------------------------------------------------------------------")


esta_chovendo = True

print("hoje eu estou com as roupas " + ("secas.", "molhadas.",) [esta_chovendo])
print("hoje eu estou com as roupas " + ("molhadas." if esta_chovendo else "secas."))

print("-------------------------------------------------------------------")


lista = [1, 2, 3, 4, 7, 9]
print(6 in lista)
print(6 not in lista)

x = 3
y = 3
z = 3

print(x is y)
print(x is not y)