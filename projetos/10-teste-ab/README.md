# Análise de um teste A/B

Projeto 10 do curso. Uma empresa testou uma página nova, com botão de chamada para ação (CTA), contra a atual. O material roda qui-quadrado, teste t, Mann-Whitney e regressão logística, chega a três p-valores diferentes e conclui que "a hipótese de a nova página obter maior taxa de conversão tem uma probabilidade muito baixa", recomendando manter a página antiga. Refiz a análise na ordem em que um teste A/B deveria ser lido.

## Os dados estão íntegros?

São 294.460 visitas. As 3.893 linhas em que o grupo e a página não batem são todas de usuários que aparecem duas vezes, com uma linha certa e outra trocada: 1.998 viram as duas páginas e 1.895 foram registrados nos dois grupos. O material apaga só a linha trocada, como se a outra fosse a verdadeira. Tirei o usuário inteiro, o que deixa 286.672 usuários, sem duplicados, divididos meio a meio (p de 0,84 para a divisão 50/50).

## A diferença e o intervalo

| | usuários | conversão |
|---|---|---|
| controle (sem CTA) | 143.391 | 11,873% |
| tratamento (com CTA) | 143.281 | 12,018% |

Teste z de duas proporções, qui-quadrado sem correção e regressão logística dão o mesmo p-valor, 0,23. Os números diferentes do material vinham da correção de Yates no qui-quadrado e de teste t e Mann-Whitney rodados sobre os dados sem filtro. Além disso, o Shapiro-Wilk numa variável 0/1 não tem sentido, e a conclusão impressa do Mann-Whitney usava o p-valor do teste t.

O intervalo de 95% da diferença vai de -0,09 a +0,38 ponto percentual. O p-valor não é a probabilidade de a página nova ser melhor, e a diferença observada até favorece a página nova. O que falta é precisão.

## O teste tinha tamanho para responder?

![Intervalo e poder](figuras/intervalo-e-poder.png)

Com 143 mil usuários por grupo, o teste detecta com 80% de chance um efeito a partir de 0,34 ponto percentual (2,9% relativos). Um efeito do tamanho do observado tinha só 22% de chance de aparecer, e exigiria 783 mil usuários por grupo. A leitura certa: o CTA não tem efeito maior que 0,34 p.p.; se esse é o menor ganho que compensa a mudança, a página atual pode ficar.

## Olhar o resultado todo dia

Neste teste, o p-valor acumulado nunca ficou abaixo de 0,13. Mas, simulando 4.000 testes A/A (duas versões iguais) com o mesmo tamanho e duração, olhar todo dia e parar no primeiro p < 0,05 dá falso positivo em 27% dos casos, contra 5,5% olhando só no fim.

![Espiadas](figuras/espiadas.png)

## Arquivos

| arquivo | conteúdo |
|---|---|
| [teste-ab.ipynb](teste-ab.ipynb) | o projeto passo a passo, com integridade, intervalo, poder e a simulação das espiadas |
| [ab.py](ab.py) | teste z de duas proporções com intervalo, tamanho de amostra, efeito mínimo detectável, checagem da divisão dos grupos e simulação A/A |
| [test_ab.py](test_ab.py) | testes (teste z e intervalo contra o statsmodels e o qui-quadrado, tamanho de amostra contra o `NormalIndPower`, inflação do falso positivo) |
| `dados/` | o dataset do curso |

## Como rodar

```
pip install -r ../../requirements.txt
python -m pytest
```
