
funcionario = input("Informe o nome do Funcionário: ")
mes= input("Infome o Mês: ")
vendas= float(input(f"Informe quantas vendas foram feitas pelo Funcionário, {funcionario}:"))
comissao= float((vendas*0.1)+1200 )
bruto= 1200+comissao
print(f"{funcionario},fez ${vendas} em vendas no mês de {mes}. \nteve a comissão de ${comissao}. \nSeu salário bruto foi de ${bruto}.")

