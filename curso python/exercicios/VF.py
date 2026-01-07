salario = float(input("informe o salario: "))
ir= float(input("informe o IR: "))
salliq= float(input("informe o Salario liquido: "))


print("salário liquido é maior ou igual à 100?" , salliq>=100)
print("Salário liquido é menor que 190? ",salliq < 190)
print("Salário liquido é igual ao salario menos o Imposto de Renda? ",salliq == salario - ir)
