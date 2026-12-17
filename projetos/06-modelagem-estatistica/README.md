# Modelagem estatística com statsmodels

Projeto 6 do curso. Num modelo estatístico, a pergunta não é só "quão bem ele acerta", e sim "o que os coeficientes dizem e com quanta confiança". O projeto tem duas partes: a regressão de expectativa de vida do material, examinada de perto, e a mesma ferramenta aplicada a ações brasileiras.

## Parte 1: expectativa de vida em 193 países

O material limpa a base, remove outliers pela regra do IQR, cria um atributo de "estilo de vida" (IMC vezes álcool) e ajusta três versões de uma regressão linear, com R² de 0,77. Olhando de perto:

- **O dicionário erra as unidades.** `inf_death` e `measles` são descritas como taxas por mil, mas chegam a 1.800 e 212.183: são contagens absolutas.
- **O filtro de IQR remove 30% da base**, e não ao acaso. Os "outliers" de população e PIB são os países grandes e ricos: dos 16 anos dos Estados Unidos sobra um, da Índia sobram três.
- **Não havia multicolinearidade.** O aviso de número de condição alto vinha da escala das colunas: os VIFs ficam entre 1,2 e 1,8, e padronizar derruba o número de condição de 2.088 para 2,6.
- **A base tem erros de digitação.** Na série do Brasil, a população vai de 175 milhões para 1,8 milhão e volta, e o IMC médio passa de 49,4 para 5,3. Marcando valores mais de 5 vezes acima ou abaixo da mediana do próprio país, 45% das populações e 22% dos PIBs estão fora da escala.
- **Cada país aparece até 16 vezes.** Com erro-padrão agrupado por país, os erros-padrão ficam de 2,4 a 3,1 vezes maiores, e a magreza deixa de ser significativa.
- **Variáveis que não explicam o que parecem.** A mortalidade adulta é parte da conta da expectativa de vida, e o "estilo de vida" tem correlação de 0,88 com o álcool, que acompanha a renda.

Com efeitos fixos por país, que comparam cada país com ele mesmo ao longo dos anos, sobram HIV, vacinação e escolaridade:

![Entre e dentro dos países](figuras/entre-e-dentro.png)

## Parte 2: ações contra o Ibovespa e o dólar

Quanto cada ação sobe ou cai com o dólar, mantido o Ibovespa constante? É o coeficiente de uma regressão múltipla:

$$r_{\text{ação}} = \alpha + \beta_{\text{ibov}}\, r_{\text{ibov}} + \beta_{\text{usd}}\, r_{\text{usd}} + \varepsilon$$

Os dados são os preços ajustados de 81 ações, o Ibovespa e o dólar PTAX de dezembro de 2019 a novembro de 2026, organizados no meu projeto [Lastro](https://gabrielricardo1.github.io/lastro/) a partir do COTAHIST da B3 e do Banco Central.

![Sensibilidade ao dólar](figuras/sensibilidade-dolar.png)

Suzano e Klabin, que vendem celulose em dólar, sobem cerca de 1% e 0,8% para cada 1% de alta do dólar na semana. Educação, construção, shoppings e concessões caem. Por setor, só materiais básicos e consumo não cíclico (puxado pelos frigoríficos) têm mediana positiva.

A regressão usa retornos semanais porque a PTAX é fixada por volta das 13h e a bolsa fecha às 17h. Com dados diários, a sensibilidade sai menor em módulo em três de cada quatro ações (mediana da razão de 0,63), porque o dólar foi medido no horário errado:

![Diário contra semanal](figuras/diario-x-semanal.png)

## Arquivos

| arquivo | conteúdo |
|---|---|
| [modelagem-estatistica.ipynb](modelagem-estatistica.ipynb) | o projeto passo a passo, na ordem das aulas, mais a parte de mercado |
| [diagnostico.py](diagnostico.py) | filtro de IQR, valores fora da escala do país, VIF e regressão no Ibovespa e no dólar com erro-padrão de Newey-West |
| [mercado.py](mercado.py) | baixa e prepara os preços do site do Lastro |
| [test_diagnostico.py](test_diagnostico.py) | testes (filtro igual ao do curso, detecção de dígito perdido, recuperação de betas conhecidos, VIF contra o statsmodels) |
| `dados/` | a base do curso e os preços usados no notebook |

## Como rodar

```
pip install -r ../../requirements.txt
python -m pytest
python mercado.py   # atualiza os preços a partir do site do Lastro
```
