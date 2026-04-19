---
id: L01_ai_foundations
title: Fundamentos de Inteligencia Artificial
week: W01
objectives:
  - Comprender qué es la IA
  - Entender el concepto de agente inteligente
  - Conectar IA con problemas reales
---

:::concept
Problema: ¿Cómo puede una máquina tomar decisiones a partir de datos?

Ejemplo: predecir cuánto dejará de propina un cliente en un restaurante.
:::

:::concept
La Inteligencia Artificial es una disciplina que busca desarrollar sistemas capaces de realizar tareas que requieren inteligencia humana, como aprender, razonar y tomar decisiones.
:::

:::concept
Un sistema inteligente puede modelarse como un agente que:
- percibe el entorno
- procesa información
- toma decisiones
- ejecuta acciones
:::

:::code
# Ejemplo simple de agente

def agent(total_bill):
    if total_bill > 30:
        return "Propina alta"
    else:
        return "Propina baja"

print(agent(50))
:::

:::experiment
Modifica la lógica del agente para incluir más niveles de decisión.
:::

:::insight
Incluso reglas simples representan el principio central de la IA: transformar información en decisiones.
:::

:::concept
Tipos de Inteligencia Artificial:
- ANI (Artificial Narrow Intelligence)
- AGI (Artificial General Intelligence)
- ASI (Artificial Superintelligence)
:::

:::concept
Campos principales de la IA:
- Machine Learning
- Procesamiento de Lenguaje Natural
- Visión por Computador
- Sistemas Expertos
:::

:::exercise
Implementa un agente que clasifique valores numéricos en tres categorías.
:::

:::bibliography
id: ref_russell2010
type: book
author: Stuart Russell
title: Artificial Intelligence: A Modern Approach
year: 2010
:::