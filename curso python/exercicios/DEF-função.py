#Funções em PY

#Coleções de codigos compactados
# serve para organizar o codigo
# a intenção é o reuso do codigo no cotidiano


def big_mac(): 
    print("Sanduiche big mac")

#a função tem que ser chamada para executar

#print("inicio")
#big_mac()
#big_mac()
#print("Fim")


#a ideia da função é fazer alguma coisa bem feita

def fazer_big_mac(nome):
    print(f"Sanduiche big mac {nome}")
#def fazer_quartierao(nome):
#    print(f"sanduiche quarteirão {nome}")

#fazer_big_mac("Weydson")
#fazer_big_mac("Rodrigues")
#fazer_quartierao("Skiwalker")

def fazer_batata(tamanho):
    print(f"batata {tamanho}")

def preparar_refrigerante(tipo,tamanho):
    print(f"{tipo} {tamanho}")

#fazer_big_mac("Weydson")
#fazer_batata("Grande")
#preparar_refrigerante("coca","média")

def fazer_combo_big_mac(nome, tamanho_batata,tipo_refri,tamanho_refri):
    fazer_big_mac(nome)
    fazer_batata(tamanho_batata)
    preparar_refrigerante(tipo_refri,tamanho_refri)

#fazer_combo_big_mac("Weydson","Grande","coca","Médio")

#recebe diversos atributos
#reutiliza o codigo não precisando da repetição

def soma_num(num1,num2):
    return num1+num2

resultado = soma_num(15,20)
print(resultado)

def maior_num(lista_num):
    lista_num.sort()
    lista_num.reverse()
    maior_num = lista_num[0]
    return maior_num

resultado = maior_num([21,212,11,512,555,241,1,3,2,5,255,-55,-9,-85,86,22])
print(resultado)