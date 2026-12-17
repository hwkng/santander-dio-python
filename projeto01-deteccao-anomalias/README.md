# Conclusões

Durante as análises, foi identificado que aproximadamente 99,83% das transações pertencem à classe de operações legítimas, enquanto apenas 0,17% representam fraudes. Essa característica demonstra por que a acurácia, isoladamente, não é uma métrica adequada para avaliar modelos nesse cenário, uma vez que um classificador poderia apresentar uma acurácia elevada mesmo identificando poucas transações fraudulentas.

Na etapa de modelagem, foram implementados dois algoritmos de classificação: Regressão Logística e Random Forest.

A Regressão Logística apresentou precisão de 0,86, recall de 0,62 e F1-score de 0,71 para a classe de fraudes. Já o Random Forest apresentou precisão de 0,84, recall de 0,76 e F1-score de 0,79.

A comparação demonstrou melhor desempenho do Random Forest na identificação de transações fraudulentas, principalmente pelo aumento do recall, indicando maior capacidade de reconhecer fraudes reais. A utilização de `class_weight='balanced'` também permitiu considerar o desbalanceamento das classes durante o treinamento.

Na avaliação da Regressão Logística, a curva ROC apresentou AUC de aproximadamente 0,93, demonstrando boa capacidade de discriminação entre transações legítimas e fraudulentas.

Também foi explorado o ajuste do limiar de decisão (threshold), reduzindo o valor padrão de 0,5 para 0,3.

Além disso, foram exploradas técnicas de preparação e balanceamento de dados, como transformação logarítmica, padronização, undersampling e SMOTE, bem como a utilização de Pipeline para organizar o processamento e a modelagem.