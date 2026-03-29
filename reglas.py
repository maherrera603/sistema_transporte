from conocimiento import Conocimiento

class MotorReglas:
    PENALIZACION_TRANSBORDO = 3
    
    @staticmethod
    def obtener_tiempo_base(origen, destino):
        return Conocimiento.conexiones[origen][destino]

    @staticmethod
    def obtener_penalizacion_congestion(estacion):
        nivel = Conocimiento.congestion[estacion]
        return Conocimiento.penalizacion_congestion[nivel]

    @staticmethod
    def hay_transbordo(origen, destino):
        return Conocimiento.transbordos.get((origen, destino), False)

    @staticmethod
    def obtener_penalizacion_transbordo(origen, destino):
        if MotorReglas.hay_transbordo(origen, destino):
            return MotorReglas.PENALIZACION_TRANSBORDO
        return 0

    @staticmethod
    def calcular_costo_movimiento(origen, destino):
        tiempo = MotorReglas.obtener_tiempo_base(origen, destino)
        penal_congestion = MotorReglas.obtener_penalizacion_congestion(destino)
        penal_transbordo = MotorReglas.obtener_penalizacion_transbordo(origen, destino)

        return tiempo + penal_congestion + penal_transbordo

    @staticmethod
    def explicar_costo_movimiento(origen, destino):
        tiempo = MotorReglas.obtener_tiempo_base(origen, destino)
        penal_congestion = MotorReglas.obtener_penalizacion_congestion(destino)
        penal_transbordo = MotorReglas.obtener_penalizacion_transbordo(origen, destino)

        return {
            "origen": origen,
            "destino": destino,
            "tiempo_base": tiempo,
            "penalizacion_congestion": penal_congestion,
            "penalizacion_transbordo": penal_transbordo,
            "costo_total": tiempo + penal_congestion + penal_transbordo
        }
