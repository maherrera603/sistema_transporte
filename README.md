# Sistema Inteligente de Transporte

Este proyecto simula un **sistema inteligente de rutas de transporte**.
Calcula la mejor ruta entre dos estaciones usando:

- Un grafo de estaciones y tiempos base.
- Reglas de negocio (congestion y transbordos).
- Busqueda de costo minimo con cola de prioridad.

## Analisis del sistema

El sistema esta dividido en 3 capas principales:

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
```

## Requisitos

- Python 3.10+ (recomendado)
- No requiere librerias externas
- No requiere entorno virtual

## Instalacion (solo clonacion)

1. Clona el repositorio:

```bash
git clone <URL_DEL_REPOSITORIO>
cd sistema_transporte
```

No debes instalar dependencias porque el proyecto usa solo librerias estandar de Python.

## Ejecucion del proyecto

Desde la carpeta del proyecto, ejecuta:

```bash
python main.py
```

El programa pedira:
- estacion de origen
- estacion de destino

Despues mostrara:
- mejor ruta encontrada,
- costo total en minutos,
- detalle por tramo (tiempo base + penalizaciones).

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
