nome = input ('digite seu nome')
peso = float(input('digite seu peso'))
altura = float(input('digite sua altura'))
IMC = peso/(altura*altura)
if IMC < 18.5:
    print('abaixo do peso')
elif IMC <=  24.9:
    print('peso normal')
elif IMC <= 29.9:
    print('acima do peso')
elif IMC <= 34.9:
    print('obesidade grau um')
elif IMC <= 39.9:
    print('obeseidade grau dois')
else:
    ('obesidade grau 3')
