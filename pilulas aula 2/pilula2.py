import random
cotacao = float(input('Cotacao atual do dollar:'))
variacao = random.uniform(-0.015, 0.015)
nova_cotacao = cotacao * (1 + variacao)
print(f'Variação simulada: {variacao:.3%}')
print(f'Nova cotação: {nova_cotacao:.2f}')