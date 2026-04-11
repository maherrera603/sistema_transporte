from dataset import Dataset
import pandas as pd
from sklearn.cluster import KMeans

class ModeloNoSupervisado:

    def __init__(self) -> None:
        self.modelo = KMeans(n_clusters=2, random_state=42)
        self.df = None
        self.x = None
        self.grupos = None

    def cargar_datos(self):
        data = Dataset.generar_dataset()
        self.df = pd.DataFrame(data)

        self.x = self.df.drop("tiempo_real", axis=1)
        self.x = pd.get_dummies(self.x)

    def entrenar_modelo(self):
        self.modelo.fit(self.x)

    def agrupar(self):
        self.grupos = self.modelo.labels_
        self.df["grupo"] = self.grupos
        return self.grupos

    def mostrar_resultados(self):
        print( self.df[[
            "origen",
            "destino",
            "tiempo_base",
            "congestion",
            "transbordo",
            "hora",
            "lluvia",
            "grupo"
        ]] )


if __name__ == "__main__":

    modelo = ModeloNoSupervisado()
    modelo.cargar_datos()
    modelo.entrenar_modelo()
    modelo.agrupar()
    modelo.mostrar_resultados()
