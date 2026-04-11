from scipy.sparse import data
from conocimiento import Conocimiento
class Dataset:
    
    @classmethod
    def generar_dataset_manual(cls):
        datos = [
            {
                "origen": "Calle 72",
                "destino": "Calle 45",
                "tiempo_base": 5,
                "congestion": "alta",
                "transbordo": 1,
                "hora": 18,
                "lluvia": 1,
                "tiempo_real": 13
            },
            {
                "origen": "Calle 45",
                "destino": "Av. Jimenez",
                "tiempo_base": 4,
                "congestion": "media",
                "transbordo": 0,
                "hora": 10,
                "lluvia": 0,
                "tiempo_real": 6
            }
        ]

        for d in datos:
            d["tiempo_real"] = cls.calcular_tiempo_real(d["tiempo_base"], 
                                                        d["congestion"], 
                                                        d["transbordo"], 
                                                        d["hora"], 
                                                        d["lluvia"]
                                                        )

        return datos

    @classmethod
    def generar_dataset(cls):
        datos = []

        for origen, destinos in Conocimiento.conexiones.items():
            for destino, tiempo_base in destinos.items():
                congestion = Conocimiento.congestion[destino]
                transbordo = 1 if Conocimiento.transbordos.get((origen, destino), False) else 0

                registro = {
                    "origen": origen,
                    "destino": destino,
                    "tiempo_base": tiempo_base,
                    "congestion": congestion,
                    "transbordo": transbordo,
                    "hora": 18, # valor fijo para este ejemplo
                    "lluvia": 0 # valor fijo para este ejemplo
                }

                registro["tiempo_real"] = cls.calcular_tiempo_real(
                    registro["tiempo_base"],
                    registro["congestion"],
                    registro["transbordo"],
                    registro["hora"],
                    registro["lluvia"]
                )

                datos.append(registro)

        return datos


    @staticmethod
    def calcular_tiempo_real(tiempo_base, congestion, transbordo, hora, lluvia):
        
        #penalizacion por congestion
        if congestion == "baja":
            penal_cong = 0
        elif congestion == "media":
            penal_cong = 2
        else:
            penal_cong = 5

        #penalizacion por transbordo
        penal_trans = 3 if transbordo else 0

        #hora pico
        penal_hora = 3 if hora in [7, 8, 17, 18] else 0

        # lluvia
        penal_lluvia = 2 if lluvia else 0

        return tiempo_base + penal_cong + penal_trans + penal_hora + penal_lluvia

