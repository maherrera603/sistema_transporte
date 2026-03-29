
class Conocimiento:

    # 1. estaciones del sistema
    stations = [
        "Portal Norte",
        "Calle 100",
        "Calle 72",
        "Calle 45",
        "Av. Jimenez",
        "Museo del Oro"
    ]

    # 2. Conexion entre estaciones (grafo)
    # cada estacion tiene vecinos y el tiempo para llegar

    conexiones = {
        "Portal Norte": {
            "Calle 100": 8
        },
        "Calle 100": {
            "Portal Norte": 8,
            "Calle 72": 6
        },
        "Calle 72": {
            "Calle 100": 6,
            "Calle 45": 5
        },
        "Calle 45": {
            "Calle 72": 5,
            "Av. Jimenez": 4,
        },
        "Av. Jimenez": {
            "Calle 45": 4,
            "Museo del Oro": 3
        },
        "Museo del Oro":{
            "Av. Jimenez": 3
        }
    }

    # 3. Nivel de congestion por estacion
    congestion  = {
        "Portal Norte": "alta",
        "Calle 100": "media",
        "Calle 72": "alta",
        "Calle 45": "media",
        "Av. Jimenez": "baja",
        "Museo del Oro": "baja"
    }

    # 4. penalizacion por congestion ( para usar luego en reglas )
    penalizacion_congestion = {
        "baja": 0,
        "media": 2,
        "alta": 5
    }

    # 5. informacion de transbordos ( simplificado )
    # True = requiere cambio / penalizacion
    transbordos = {
        ("Calle 72", "Calle 45"): True,
        ("Calle 45", "Av. Jimenez"): False
    }
