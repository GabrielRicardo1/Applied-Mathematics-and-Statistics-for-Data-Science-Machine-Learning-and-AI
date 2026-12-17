# Testes das suposições da regressão linear

Projeto 8 do curso. O material ajusta uma regressão para explicar a "taxa de ocupação de imóveis" e valida as suposições do modelo com testes estatísticos: linearidade, independência dos erros, variância constante, normalidade e ausência de multicolinearidade. O modelo passa em quase tudo. Refazendo cada passo, quase nenhum teste mediu o que dizia medir.

## Parte 1: o dataset do curso

- **É o Boston Housing com outros nomes.** O alvo é o valor mediano das casas, não ocupação, e a coluna `consumo_medio_energia` é a variável B, construída a partir da proporção de moradores negros do bairro (o scikit-learn retirou o dataset por isso). Mantive a análise, com os nomes originais ao lado.
- **Os "outliers" de imposto não são erros.** São 132 bairros com o mesmo imposto (666) e o mesmo índice de acesso a rodovias (24), todos de um mesmo município, nas linhas 356 a 487. Eles sozinhos fazem a correlação entre as duas colunas, que cai para 0,18 sem eles.

  ![Imposto 666](figuras/imposto-666.png)

- **O VIF foi calculado sem constante.** Esse VIF "não centrado" dá 79,9; o correto, igual ao das variáveis padronizadas, dá 8,2 e 10,0. O problema não era a escala.
- **Três testes dependem da ordem das linhas e foram aplicados depois de o `train_test_split` embaralhar tudo.** O rainbow (que testa linearidade, não variância) deu p de 0,73 no material; em ordens aleatórias, qualquer coisa entre 0,20 e 0,87. Ordenado pela distância ao centro dos dados, p = 0,0015, e adicionar o quadrado dos quartos e o log do LSTAT resolve (p = 0,37). O Durbin-Watson vai de 2,01 embaralhado para 1,06 na ordem do arquivo, que é geográfica: bairros vizinhos têm erros parecidos.

  ![Durbin-Watson e a ordem](figuras/durbin-watson-ordem.png)

- **A variância não é constante.** Breusch-Pagan com p de 8 x 10⁻⁷, e o Goldfeld-Quandt também rejeita quando ordenado por uma variável que faz sentido. Com erro-padrão robusto (HC3), as sete variáveis continuam significativas, mas o erro do número de quartos fica 1,55 vez maior.
- **O alvo é censurado em 50.** Nos bairros no teto, o valor registrado já fica 43% acima do que o modelo prevê, e o verdadeiro é maior ainda: o censo anotou 50 para tudo o que passava de 50.
- **O conjunto de teste nunca foi usado.** No teste, o modelo final tem R² de 0,716; com as curvas, 0,782.

## Parte 2: as mesmas suposições no beta de 81 ações

A regressão de cada ação no Ibovespa (o beta) é a mais usada em renda variável, e o diagnóstico sai o espelho do caso dos imóveis: a independência passa (Durbin-Watson com mediana de 2,00), mas a normalidade nunca passa, o ARCH acusa variância que muda no tempo em 89% das ações e o rainbow rejeita em 86%. O beta continua razoável, mas o erro-padrão do `summary` fica, na mediana, com metade do tamanho certo (razão HC3 / OLS de 2,04).

![Suposições nas ações](figuras/suposicoes-acoes.png)

## Arquivos

| arquivo | conteúdo |
|---|---|
| [testes-de-suposicoes.ipynb](testes-de-suposicoes.ipynb) | o projeto passo a passo, na ordem das aulas, com cada teste refeito, mais a parte das ações |
| [suposicoes.py](suposicoes.py) | VIF à mão (com e sem constante), Durbin-Watson, bateria de testes de um OLS e leitura de coeficientes em log |
| [test_suposicoes.py](test_suposicoes.py) | testes (VIF e Durbin-Watson contra o statsmodels, VIF sem constante igual ao do material, Breusch-Pagan em variância crescente) |
| `dados/` | o dataset do curso |

Os preços das ações vêm da pasta de dados do [projeto 6](../06-modelagem-estatistica/).

## Como rodar

```
pip install -r ../../requirements.txt
python -m pytest
```
