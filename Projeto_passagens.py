# Código para calcular quanto será necessário colocar no cartão de passagem para durar o mês todo

# Lavando-se em consideração que faço uso do transporte 3 dias por semana e, em dois desses dias, vou ao estágio e faculdade.

# Valor da passagem inteira
valor_passagem = 4.90

# Contagem de vezes em que pego o ônibus por cada dia da semana
segunda = 3
terça = 2
quarta = 3

# Contagem de vezes em que pego o ônibus por semana:
semana = segunda + terça + quarta

# Contagem de vezes em que pego o ônibus por mês:
mês = semana * 4

# Valor fixo mensal da passagem:
valor_fixo = valor_passagem * mês


# Valor que já está no cartão do mês anterior
valor_remanescente = float(input("Digite o valor que já tem no cartão: "))

# Valor a ser colocado no mês:
valor_colocado = float(input("Digite o valor a ser colocado no cartão de passagem: "))

# Demais informações:
numero_passagens = 0
total = valor_colocado + valor_remanescente
# Código para saber se o valor que eu depositar no cartão dá para o mês todo:

if total > valor_fixo:
    sobra_valor = int(total - valor_fixo)
    sobra_passagens = int(sobra_valor / valor_passagem)
    print(f"Fique tranquilo! O valor do cartão dá para o mês. Ainda irá sobrar uns {sobra_valor} reais, o que dá, mais ou menos, {sobra_passagens} passagens." )
else:
    valor_faltante = int(valor_fixo - total)
    print(f"Cuidado! O valor que você colocou não dá para o mês todo. Fica faltando, aproximadamente, {valor_faltante} reais!")