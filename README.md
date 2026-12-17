# Matemática e Estatística Aplicada para Data Science, Machine Learning e IA

Exercícios, anotações e projetos do curso de mesmo nome da Data Science Academy. Tudo em Python, com NumPy fazendo as contas que as bibliotecas de machine learning escondem.

Nos projetos, sigo o roteiro das aulas e depois vou além: confiro cada implementação contra o scikit-learn, testo o código e aplico a técnica em dados reais. Quando o material do curso tem um erro, ele fica documentado no notebook junto com a correção.

## Projetos

O curso tem 10 projetos. Vou adicionando conforme avanço.

| # | Projeto | Matemática | O que saiu dele |
|---|---|---|---|
| 1 | [Recomendação de filmes](projetos/01-recomendacao-de-filmes) | vetores, norma, similaridade de cosseno | Um erro de índice no código original fazia 45% dos filmes receberem as recomendações de outro filme. Corrigido, e avaliado contra sorteio e distância euclidiana. |
| 2 | [Rede neural do zero](projetos/02-rede-neural-do-zero) | produto de matrizes, regra da cadeia, gradiente descendente | Pesos iguais aos do scikit-learn. Aplicado a 1.000 pedidos de crédito: com a matriz de custo do banco, o limiar certo corta o custo em 30%. |
| 3 | [PCA com autovetores](projetos/03-pca-autovetores) | covariância, autovalores e autovetores, SVD | O dataset do curso não é de alunos, são linhagens de câncer de pulmão, e o 1º componente separa os dois tipos. Na curva de juros do Tesouro, nível e inclinação explicam 96% da variação diária. |
| 4 | [Transformer para séries temporais](projetos/04-transformer-series-temporais) | atenção, produto escalar, softmax, codificação posicional | Na série do curso, uma regressão linear de 51 coeficientes chega ao piso do ruído e o Transformer de 275 mil parâmetros empata com repetir o último valor. Na volatilidade do BOVA11, empata com o modelo HAR de 4 coeficientes. |
| 5 | [Variáveis categóricas](projetos/05-variaveis-categoricas) | codificação one-hot, ordinal e target encoding, qui-quadrado | A diferença entre as estratégias do curso era ruído. No crédito, uma coluna de puro sorteio, com target encoding calculado antes da divisão, leva a AUC de 0,77 para 0,89. |
| 6 | [Modelagem estatística](projetos/06-modelagem-estatistica) | regressão linear, VIF, erro-padrão agrupado, efeitos fixos | Na base de expectativa de vida, o filtro de outliers remove os países grandes e ricos e os erros-padrão estavam subestimados de 2,4 a 3,1 vezes. Aplicado a 81 ações: quanto cada uma sobe ou cai com o dólar, mantido o Ibovespa. |

![Curva de juros](projetos/03-pca-autovetores/figuras/curva-componentes.png)

![Sensibilidade ao dólar](projetos/06-modelagem-estatistica/figuras/sensibilidade-dolar.png)

## Exercícios

| capítulo | assunto |
|---|---|
| [cap03-formulas-em-codigo](exercicios/cap03-formulas-em-codigo) | fórmulas traduzidas para código: área, temperatura, equações, média, fatorial, Fibonacci, juros compostos |
| [cap04-funcoes-e-graficos](exercicios/cap04-funcoes-e-graficos) | funções linear, quadrática, senoidal, exponencial e logarítmica com gráficos |
| [cap08-distancia-entre-vetores](exercicios/cap08-distancia-entre-vetores) | distância euclidiana, validação, N dimensões, distância de cada linha de uma matriz |
| [cap10-operacoes-com-matrizes](exercicios/cap10-operacoes-com-matrizes) | soma, produto, transposta, traço e determinante por Laplace, com e sem NumPy |
| [cap10-determinante-e-inversa](exercicios/cap10-determinante-e-inversa) | determinante, inversa 2x2 à mão, matriz singular, número de condição |
| [cap18-distribuicoes-de-probabilidade](exercicios/cap18-distribuicoes-de-probabilidade) | uniforme, binomial, Poisson, geométrica e binomial negativa, com fórmula, scipy e simulação |

## Anotações

| notebook | assunto |
|---|---|
| [algebra-linear-com-numpy](anotacoes/algebra-linear-com-numpy.ipynb) | Lab 5: tensores, shapes, produto de matrizes, normas, determinante, inversa, sistemas lineares, autovalores e PCA |
| [calculo-e-derivadas](anotacoes/calculo-e-derivadas.ipynb) | Lab 6: limites, derivadas, regra da cadeia, gradiente de um neurônio e gradiente descendente |
| [distribuicoes-discretas](anotacoes/distribuicoes-discretas.ipynb) | Lab 7: as seis distribuições discretas conferidas por fórmula, scipy e simulação, e a sobredispersão nos dias de movimento forte do Ibovespa |

## Como rodar

```
python -m venv .venv
.venv\Scripts\activate           # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest projetos        # testes dos projetos
jupyter lab
```
