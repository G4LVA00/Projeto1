from datetime  import datetime, timedelta

try:

    investimento = (input('Escola o tipo de investimento (CDB ou LCI): '))
    capital = float(input('digite quanto sera investido: '))
    parcelas = float(input('quantas parcelas serão: '))
    taxa = float(input('digite a taxa de juros que voce ira aplicar: '))

    data_inicio = datetime.now()

    montefinal = capital * (1+taxa/100)**parcelas

    vencimento = data_inicio + timedelta(weeks=4*parcelas)

except ValueError:
    print('Entrada incorreta! Tente Novamente!!!')
    print('Presione Enter para Sair...')
    
else:
    print('\nResumo do investimento')
    print(f'Capital inicio: R$ {capital:.2f}')
    print(f'Taxa de juros: {taxa} % ao mês')
    print(f'Numero de meses: {parcelas}')
    print(f'\nMontante final: R$ {montefinal:.2f}')
    print(f'Data de aplicação: {data_inicio.strftime("%d/%m/%Y")}')
    print(f'Data de vencimento: {vencimento.strftime("%d/%m/%Y")}')
