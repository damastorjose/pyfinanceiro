# 💸 PyFinanceiro — Análise de Registros Financeiros

Script em Python desenvolvido para automatizar a análise de dados contábeis a partir de arquivos CSV, calculando indicadores de desempenho financeiro e exportando um relatório consolidado em texto.

## 🚀 Funcionalidades

O script lê o arquivo `dados_financeiros.csv` (ignora o cabeçalho e extrai as colunas `Data` e `Lucros/Perdas`) para calcular:

- **Total de meses:** Quantidade total de períodos registrados (`len(meses)`).
- **Valor total:** Soma líquida acumulada de todos os lucros e perdas (`sum(lucros_perdas)`).
- **Média geral:** Valor médio dos lucros/perdas ao longo dos meses.
- **Variação média:** Média das diferenças mensais calculadas entre períodos consecutivos.
- **Maior aumento nos lucros:** Identificação do mês e do maior salto positivo registrado (`max`).
- **Maior redução nos lucros:** Identificação do mês e da maior queda registrada (`min`).
- **Exportação de relatório:** Geração automática do arquivo `relatorio.txt`.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- Manipulação nativa de arquivos (`open`, `with`) e estruturas de dados em listas.

## 📁 Estrutura do Projeto

```text
pyfinanceiro/
├── .gitignore              # Arquivos ignorados pelo Git
├── dados_financeiros.csv   # Base de dados de entrada (Data, Lucros/Perdas)
├── descricao.txt           # Enunciado e requisitos do desafio
├── financeiro.py           # Script principal de análise
├── README.md               # Documentação do projeto
└── relatorio.txt           # Relatório gerado após a execução
```

## 💻 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/damastorjose/pyfinanceiro.git
   ```

2. **Acesse a pasta do projeto:**
   ```bash
   cd pyfinanceiro
   ```

3. **Execute o script:**
   ```bash
   python financeiro.py
   ```

## 📊 Exemplo de Saída (`relatorio.txt`)

```text
Analise Financeira
-------------------------
Total de meses: 86
Valor total: \$ 38382578
Média: \$ 446309.05
Variação média: \$ -2315.12
Maior aumento nos lucros: Feb-2012 (\$ 1926159)
Menor redução nos lucros: Sep-2013 (\$ -2196167)
```
