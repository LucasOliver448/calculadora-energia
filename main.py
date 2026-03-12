# Calculadora de Consumo de Energia

potencia = float(input("Digite a potência do aparelho em watts (W): "))
hora_por_dia = float(input("Quantas horas por dia(h): "))
horas_por_mes = hora_por_dia * 30

# Calculo do consumo de energia em kwh

consumo = potencia * horas_por_mes / 1000
print(f"O consumo de energia do aparelho é: '{consumo: .2f}' kwh")

tarifa = float(input("Digite a tarifa de energia em reais por kwh (R$): "))
custo =consumo * tarifa
print(f"O custo do consumo de energia é: R$ '{custo: .2f}'")










