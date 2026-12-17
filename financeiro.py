meses = list()
lucros_perdas = list()

with open('dados_financeiros.csv', 'r', encoding='utf8') as arquivo:
    next(arquivo) 
    for linha in arquivo:
        mes, resultado = linha.strip().split(',')
        lucros_perdas.append(int(resultado))
        meses.append(mes)

mudancas_lp = list()

for i in range(len(lucros_perdas) - 1):
    mudancas_lp.append(lucros_perdas[i + 1] - lucros_perdas[i])

with open('relatorio.txt', 'w', encoding='utf8') as saida:
    print(f"Analise Financeira", file=saida)
    print('-' * 25, file=saida)
    print(f'Total de meses: {len(meses)}', file=saida) 
    print(f'Valor total: $ {sum(lucros_perdas)}', file=saida) 
    print(f'Média: $ {float(sum(lucros_perdas) / len(lucros_perdas)):.2f}', file=saida) 
    print(f'Variação média: $ {sum(mudancas_lp) / (len(mudancas_lp)):.2f}', file=saida) 
    print(f'Maior aumento nos lucros: {meses[mudancas_lp.index(max(mudancas_lp)) + 1]} ($ {max(mudancas_lp):.0f})', file=saida) 
    print(f'Menor redução nos lucros: {meses[mudancas_lp.index(min(mudancas_lp)) + 1]} ($ {min(mudancas_lp):.0f})', file=saida) 