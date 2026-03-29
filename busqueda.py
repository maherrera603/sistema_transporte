from heapq import heappush, heappop
from conocimiento import Conocimiento
from reglas import MotorReglas

class Busqueda:
    @staticmethod
    def obtener_vecinos(estacion):
        return Conocimiento.conexiones.get(estacion, {})

    @staticmethod
    def buscar_mejor_ruta(origen, destino):
        cola = []
        heappush(cola, (0, origen, [ origen ]))

        visitados = {}
        while cola:
            costo_actual, estacion_actual, ruta_actual = heappop(cola)

            if estacion_actual == destino:
                return {
                    "ruta": ruta_actual,
                    "costo_total": costo_actual
                }

            if estacion_actual in visitados and visitados[estacion_actual] <= costo_actual:
                continue

            visitados[estacion_actual] = costo_actual

            vecinos = Busqueda.obtener_vecinos(estacion_actual)

            for vecino in vecinos:
                costo_movimiento = MotorReglas.calcular_costo_movimiento(estacion_actual, vecino)
                nuevo_costo = costo_actual +  costo_movimiento
                nueva_ruta = ruta_actual + [vecino]

                heappush(cola, ( nuevo_costo, vecino, nueva_ruta ))

        return None
