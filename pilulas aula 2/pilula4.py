import statistics as st
lote1 = float(input('Producao lote 1: '))
lote2 = float(input('Producao lote 2:'))
lote3 = float(input('Producao lote 3: '))
media = st.mean( ( lote1, lote2, lote3) )
desvio = st.stdev( (lote1, lote2, lote3 ) )
print(f'Média {media: .2f}')
print(f'Desvio padrão {desvio: .2f}')