# Optimización de Distribución de Planta mediante Algoritmo Genético con Búsqueda Local GWO

Proyecto de grado — Ingeniería Industrial  
Universidad de Santander (UDES)

---

## Descripción del Problema

La **distribución de planta** (Facility Layout Problem, FLP) consiste en determinar la disposición física óptima de departamentos dentro de una instalación industrial. Una distribución bien diseñada puede reducir los costos de manejo de materiales entre un 10% y un 30%, lo que representa entre el 20% y el 50% del costo operativo total de una planta.

Este proyecto resuelve una variante específica conocida como **UA-FLP** (Unequal Area Facility Layout Problem), que modela departamentos con áreas desiguales en un plano continuo rectangular — una representación mucho más fiel a la realidad industrial que los modelos con áreas iguales.

El caso de estudio es un **restaurante** con dos espacios físicamente separados:

- **Planta de producción** — 5 departamentos (Producción, Cocción, Almacenamiento, Oficina, Almacén de gaseosas)
- **Área de restaurante** — 4 departamentos (Cocina, Comedor 1, Comedor 2, Comedor 3)

El objetivo es minimizar el **Costo de Manejo de Materiales (MHC)**, que cuantifica el costo total de transportar materiales entre todos los pares de departamentos en función de sus flujos y distancias rectilíneas.

---

## Metodología

### Codificación de la solución — Flexible Bay Structure (FBS)

Cada solución se representa mediante dos cromosomas independientes, uno por instalación. Cada cromosoma está compuesto por:

- **Vector de permutaciones** — el orden en que los departamentos se ubican en el plano
- **Vector de quiebres FBS** — valores 0/1 que determinan cómo se agrupan los departamentos en bahías

Las bahías son franjas verticales de ancho variable. El ancho de cada bahía se calcula como la suma de las áreas de sus departamentos dividida entre el largo de la instalación. Este método garantiza que todos los departamentos quepan exactamente dentro del rectángulo de la planta.

### Función de fitness

El fitness de cada individuo se calcula en seis pasos:

1. Decodificar el cromosoma en bahías usando FBS
2. Calcular el ancho de cada bahía y el alto de cada departamento
3. Calcular los centroides (x, y) de cada departamento
4. Calcular la distancia rectilínea entre cada par de departamentos
5. Calcular el MHC como la sumatoria de flujo × distancia para todos los pares
6. Aplicar penalización por departamentos con tasa de aspecto superior a 4

```
fitness = MHC + (departamentos_suboptimos³) × MHC
```

Donde `departametos_suboptimos` es el número de departamentos cuya relación largo/ancho supera el límite permitido.

### Algoritmo Genético (GA)

El GA evoluciona una población de soluciones a través de operadores genéticos estándar:

- **Selección por torneo** — elige los mejores padres mediante competencia aleatoria entre k candidatos
- **Cruce OX1** — operador Order Crossover que garantiza permutaciones válidas sin departamentos repetidos ni faltantes
- **Mutación** — swap aleatorio entre departamentos y flip de quiebres con probabilidad controlada
- **Reemplazo por elitismo** — conserva los mejores individuos entre padres e hijos

### Búsqueda Local GWO (Grey Wolf Optimizer)

Después de cada generación el GA aplica el GWO como operador de refinamiento sobre los tres mejores individuos (alfa, beta, delta), inspirado en la jerarquía de caza de los lobos grises:

- **Comportamiento de búsqueda** — genera soluciones vecinas mediante modificaciones aleatorias y conserva las mejoras
- **Comportamiento de ataque** — acerca a beta y delta hacia la solución alfa intercambiando departamentos que difieren entre ellos

Esta combinación GA + GWO permite al algoritmo tanto explorar ampliamente el espacio de soluciones como explotar las zonas más prometedoras, logrando convergencia más rápida que el GA puro.

---

## Estructura del Proyecto

```

```

### Clases principales

**`Departamento`** — representa un departamento con sus atributos fijos (código, nombre, área) y calculados (ancho, alto, centroide x, centroide y).

**`Genoma`** — representa una solución completa con dos cromosomas independientes (planta de produccion y area de restaurante). Contiene toda la lógica de evaluación del fitness, incluyendo la decodificación FBS, el cálculo de centroides y el MHC.

**`Poblacion`** — gestiona la evolución del conjunto de soluciones. Implementa los operadores genéticos, el ciclo generacional y la búsqueda local GWO.

---

## Tecnologías

- Python 3.13.7
- Librería `random` — generación de soluciones aleatorias y operadores estocásticos
- Librería `copy` — copia profunda de objetos para garantizar independencia entre individuos
- Librería `Matplotlib` — representacion grafica del mejor genoma y matriz de flujo

---

## Parámetros del Algoritmo

| Parámetro | Valor | Descripción |
|---|---|---|
| Tamaño de población | 100 | Número de soluciones por generación |
| Máximo de generaciones | 300 | Criterio de parada |
| Probabilidad de mutación | variable | Probabilidad de swap/flip en vectores |
| k torneo | 3 | Candidatos por torneo de selección |
| Iteraciones GWO | 10 | Refinamientos por líder por generación |
| Theta GWO | 0.4 | Fracción del vector modificada en búsqueda |
| Max tasa de aspecto | 4 | Límite de elongación por departamento |

---

## Resultados

El algoritmo encuentra consistentemente distribuciones con un MHC de aproximadamente **9,551 unidades**, minimizando los costos de manejo de materiales entre los 9 departamentos de las dos instalaciones separadas por 43 metros.

La convergencia con GA + GWO es significativamente más rápida que con GA puro, encontrando soluciones de igual calidad en las primeras generaciones del ciclo evolutivo.

---

## Contexto Académico

Este proyecto es el trabajo de grado para optar al título de **Ingeniero Industrial**. Adapta la metodología FBS + MHC documentada en la literatura científica del UA-FLP, reemplazando el optimizador de lobo gris discreto (DGWO) utilizado en trabajos previos por un algoritmo genético con búsqueda local GWO, lo que constituye una contribución novedosa al campo de la optimización de distribución de plantas.

**Referencias metodológicas principales:**
- Cáceres-Gelvez, S. (2021). Integrated optimization of the unequal-area facility layout and the flow shop group scheduling problems.
- Tate, D. M. & Smith, A. E. (1995). Unequal-area facility layout by genetic search.
- Mirjalili, S., Mirjalili, S. M., & Lewis, A. (2014). Grey Wolf Optimizer.
