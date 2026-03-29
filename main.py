from busqueda import Busqueda
from reglas import MotorReglas


class Main:

    @staticmethod
    def ejecutar():
        origen = input("Ingrese la estacion de origen: ").strip()
        destino = input("Ingrese la estacion de destino: ").strip()

        resultado = Busqueda.buscar_mejor_ruta(origen, destino)

        if resultado is None:
            print("No se encontro una ruta entre las estaciones indicadas")
            return

        print("\nMejor ruta encontrada:")
        print(" -> ".join(resultado["ruta"]))
        print(f"Costo total: {resultado['costo_total']} minutos")

        print("\nDetalle del recorrido:")
        ruta = resultado["ruta"]
        for i in range(len(ruta) - 1):
            origen_tramo = ruta[i]
            destino_tramo = ruta[i + 1]

            detalle = MotorReglas.explicar_costo_movimiento(origen_tramo, destino_tramo)

            print(f"\nTramo: {origen_tramo} -> {destino_tramo}")
            print(f"  Tiempo base: {detalle['tiempo_base']} minutos")
            print(f"  Penalizacion por congestion: {detalle['penalizacion_congestion']}")
            print(f"  Penalizacion por transbordo: {detalle['penalizacion_transbordo']}")
            print(f"  Costo del tramo: {detalle['costo_total']}")


if __name__ == "__main__":
    Main.ejecutar()
