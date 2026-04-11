from dataset import Dataset
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor


class ModeloSupervisado:

    def __init__(self):
        self.modelo = RandomForestRegressor()
        self.x_train = None
        self.x_test = None
        self.y_train = None
        self.y_test = None
        self.predicciones = None

    def cargar_datos(self):
        data = Dataset.generar_dataset()
        df = pd.DataFrame(data)

        x = df.drop("tiempo_real", axis=1)
        y = df["tiempo_real"]

        x = pd.get_dummies(x)

        self.x_train, self.x_test, self.y_train, self.y_test = train_test_split(
            x, y, test_size=0.2
        )

    def entrenar_modelo(self):
        self.modelo.fit(self.x_train, self.y_train)

    def predecir(self):
        self.predicciones = self.modelo.predict(self.x_test)
        return self.predicciones

    def mostrar_resultados(self):
        print("Predicciones:", self.predicciones)
        print("Valores reales:", self.y_test.values)


if __name__ == "__main__":
    modelo = ModeloSupervisado()
    modelo.cargar_datos()
    modelo.entrenar_modelo()
    modelo.predecir()
    modelo.mostrar_resultados()
