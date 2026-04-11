# Sistema Inteligente de Transporte

Este proyecto simula un **sistema inteligente de rutas de transporte**.
Calcula la mejor ruta entre dos estaciones usando:

- Un grafo de estaciones y tiempos base.
- Reglas de negocio (congestion y transbordos).
- Busqueda de costo minimo con cola de prioridad.

Ademas, en este proyecto se trabajan **tres sistemas separados** que se ejecutan de forma independiente:

1. Sistema inteligente basado en reglas.
2. Modelo supervisado.
3. Modelo no supervisado.

## Analisis del sistema

El sistema inteligente basado en reglas esta dividido en 3 capas principales:

1. `conocimiento.py`
Define la base de conocimiento:
- estaciones disponibles,
- conexiones entre estaciones (grafo con tiempos base),
- nivel de congestion por estacion,
- penalizaciones por congestion,
- tramos con transbordo.

2. `reglas.py`
Implementa el motor de reglas:
- obtiene tiempo base,
- agrega penalizacion por congestion,
- agrega penalizacion por transbordo,
- calcula y explica el costo final de cada tramo.

3. `busqueda.py`
Ejecuta la busqueda de la mejor ruta:
- usa `heapq` (cola de prioridad),
- acumula costo por tramo segun el motor de reglas,
- retorna la ruta de menor costo total.

`main.py` es el punto de entrada interactivo por consola.

## Estructura

```text
sistema_transporte/
|- main.py
|- conocimiento.py
|- reglas.py
|- busqueda.py
|- dataset.py
|- modelo_supervisado.py
|- modelo_no_supervisado.py
|- requirements.txt
```

## Requisitos

- Python 3.10+ (recomendado)
- Entorno virtual de Python (recomendado)
- Dependencias definidas en `requirements.txt`

## Instalacion

1. Clona el repositorio:

```bash
git clone <URL_DEL_REPOSITORIO>
cd sistema_transporte
```

2. Crea un entorno virtual:

```bash
python -m venv venv
```

3. Activa el entorno virtual:

```bash
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# Linux / macOS
source venv/bin/activate
```

4. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecucion de los sistemas

Los tres sistemas se ejecutan por separado, segun el objetivo que quieras probar.

1. Sistema inteligente basado en reglas:

```bash
python main.py
```

Este programa pedira:
- estacion de origen
- estacion de destino

Despues mostrara:
- mejor ruta encontrada,
- costo total en minutos,
- detalle por tramo (tiempo base + penalizaciones).

2. Modelo supervisado (entrenamiento y prediccion):

```bash
python modelo_supervisado.py
```

3. Modelo no supervisado (clustering):

```bash
python modelo_no_supervisado.py
```

## Estaciones disponibles

- Portal Norte
- Calle 100
- Calle 72
- Calle 45
- Av. Jimenez
- Museo del Oro

## Ejemplo rapido

Entrada:

```text
Origen: Portal Norte
Destino: Museo del Oro
```

Salida esperada (resumen):

```text
Portal Norte -> Calle 100 -> Calle 72 -> Calle 45 -> Av. Jimenez -> Museo del Oro
Costo total: 38 minutos
```

## Notas

- Los nombres de estaciones deben escribirse exactamente como aparecen en la lista.
- Si no existe ruta, el sistema informa que no se encontro conexion.
