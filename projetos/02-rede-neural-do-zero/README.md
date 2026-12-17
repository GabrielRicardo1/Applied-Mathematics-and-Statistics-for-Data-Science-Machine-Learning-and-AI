# Rede neural do zero com operações de matrizes

Projeto 2 do curso. Um neurônio com ativação sigmoide escrito só com NumPy: inicialização dos pesos, passada para frente, log loss, gradientes pela regra da cadeia e gradiente descendente. Um neurônio com sigmoide é uma regressão logística, e usei isso para conferir a implementação: os pesos batem com os do `LogisticRegression` do scikit-learn com diferença máxima de 0,00003.

O treino inteiro são três operações de matriz:

```
z  = X @ w + b              forward
dw = X.T @ (p - y) / n      backward
w  = w - taxa * dw          atualização
```

## Do exemplo do curso para dados reais

No curso o algoritmo é treinado com 8 pontos inventados de "transações suspeitas". Fiz essa parte e depois apliquei o mesmo neurônio na *German Credit* (UCI): 1.000 pedidos de crédito de um banco alemão, 20 atributos, 30% de maus pagadores.

| | |
|---|---|
| acerto no teste (limiar 0,5) | 79,3%, contra 70% de aprovar todo mundo |
| AUC | 0,81 |
| custo com limiar 0,5 | 238, mais que recusar todo mundo (210) |
| custo com limiar 1/6 | 165, cerca de 30% a menos |

A base vem com uma matriz de custo do banco: aprovar um mau pagador custa 5, recusar um bom custa 1. O custo é a soma do produto elemento a elemento entre a matriz de confusão e a matriz de custo, e o limiar que minimiza o custo esperado sai dela mesma: recusar quando 5p > 1 - p, ou seja, p > 1/6.

![Custo por limiar](figuras/custo-limiar.png)

## O que aprendi no caminho

- **Os hiperparâmetros do curso param o treino cedo.** Com taxa 0,01 e 1.000 iterações a perda ainda está caindo e o modelo erra 1 dos 6 pontos de treino. Com 0,1 separa todos.
- **Conferir o gradiente com a derivada numérica.** Diferença relativa de 4e-12 entre o gradiente analítico e o numérico.
- **Padronizar não é detalhe.** Sem padronização, o valor do crédito (até 18 mil) domina o gradiente, a perda oscila sem descer e o modelo acaba aprovando todo mundo.
- **Acurácia engana quando os erros têm custos diferentes.** O limiar de 1/6 derruba a acurácia de 79% para 57% e mesmo assim é a melhor decisão para o banco.
- **`drop_first` no deploy é armadilha.** O `get_dummies(drop_first=True)` tira a primeira categoria presente no lote, não a do treino. Um teste com um pedido só pegou isso.
- **Rótulos do material.** O array com os 8 rótulos no notebook original contradiz a divisão em treino e teste feita logo depois. Usei os rótulos da divisão.

![Fronteira de decisão](figuras/fronteira-decisao.png)

## Arquivos

| arquivo | conteúdo |
|---|---|
| [rede-neural-do-zero.ipynb](rede-neural-do-zero.ipynb) | o projeto passo a passo, na ordem das aulas |
| [neuronio.py](neuronio.py) | a classe: construtor, sigmoide, gradientes, treino, previsão, salvar e carregar |
| [credito.py](credito.py) | preparo da base de crédito e previsão com o modelo salvo; roda no terminal |
| [test_neuronio.py](test_neuronio.py) | testes (gradiente numérico, comparação com o sklearn, deploy) |
| `modelo/credito.json` | pesos, preparo e limiar do modelo treinado |
| `dados/credit-g.csv` | *Statlog German Credit*, obtida pelo OpenML |

## Como rodar

```
pip install -r ../../requirements.txt
python credito.py exemplos/novos_pedidos.csv
python -m pytest
```
