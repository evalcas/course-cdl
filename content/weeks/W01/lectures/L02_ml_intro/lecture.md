---
id: L02_ml_intro
title: Introducción a Machine Learning
week: W01
objectives:
  - Entender qué es Machine Learning
  - Aplicar un modelo simple
  - Interpretar resultados
---

:::concept
Problema: queremos predecir cuánto dejará de propina un cliente.

Esto nos lleva a usar Machine Learning para aprender patrones a partir de datos.
:::

:::concept
Machine Learning es un subcampo de la IA que permite a los sistemas aprender a partir de datos sin programación explícita.
:::

:::concept
Tipos principales de aprendizaje:
- Supervisado
- No supervisado
- Aprendizaje por refuerzo
:::

:::dataset
name: tips
type: url
path: https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv
:::

:::code
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv")
print(df.head())
:::

:::experiment
Explora el dataset:
- columnas disponibles
- estadísticas básicas
:::

:::visualization
Relación entre total_bill y tip
:::

:::code
import matplotlib.pyplot as plt

plt.scatter(df['total_bill'], df['tip'])
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.title("Relación entre cuenta total y propina")
plt.show()
:::

:::insight
Existe una relación entre el total de la cuenta y la propina.
:::

:::concept
Pipeline de Machine Learning:
1. Datos
2. Preprocesamiento
3. Modelo
4. Evaluación
:::

:::code
from sklearn.linear_model import LinearRegression

X = df[['total_bill']]
y = df['tip']

model = LinearRegression()
model.fit(X, y)

print("Coeficiente:", model.coef_)
:::

:::code
pred = model.predict([[50]])
print("Propina estimada:", pred)
:::

:::insight
El modelo permite hacer predicciones sobre nuevos datos, no solo describir los existentes.
:::

:::exercise
Prueba usar otra variable como predictor y analiza los resultados.
:::