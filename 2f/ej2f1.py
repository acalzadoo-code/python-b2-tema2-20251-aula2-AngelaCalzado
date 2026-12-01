"""
Enunciado:
Desarrolla un conjunto de funciones que permitan cargar, guardar y visualizar el conjunto de datos de vinos mediante
Pandas, Matplotlib, Seaborn y Pickle.

Funciones a desarrollar:
- create_histograms(df: DataFrame, features: List[str]) -> matplotlib.figure.Figure:
    Descripción:
    Genera histogramas para un conjunto de datos de vinos, diferenciando las muestras según su clase de vino.
    Parámetros:
        - df (pd.DataFrame): DataFrame que contiene los datos del conjunto de vinos.
        - features (List[str]): Lista de nombres de las características para las cuales se generarán los histogramas.

- save_img_pickle(fig: Figure, filename: str) -> None:
    Descripción:
    Guarda una figura de Matplotlib en un archivo utilizando Pickle, lo que permite su recuperación y visualización
    posterior sin necesidad de regenerar el gráfico.
    Parámetros:
        - fig (matplotlib.figure.Figure): Figura que se desea guardar.
        - filename (str): Ruta del archivo donde se guardará la figura.

- load_and_display_figure(filename: str) -> matplotlib.figure.Figure:
    Descripción:
    Carga y muestra una figura guardada previamente desde un archivo.
    Parámetros:
        - filename (str): Ruta del archivo donde se encuentra guardada la figura.

Ejemplo:
    df_wine = pd.DataFrame(data=wine.data, columns=wine.feature_names)
    df_wine['target'] = pd.Categorical.from_codes(wine.target, wine.target_names)

    fig_histograms = create_histograms(df_wine, df_wine.columns[:6])
    save_figure(fig_histograms, 'data/histograms_wine.pickle')

Salida esperada:
- Visualización de histogramas para las primeras seis características del conjunto de datos de vinos, con
diferenciación por clase de vino.
- Guardar en un archivo la figura que contiene el histograma, permitiendo su posterior recuperación y visualización
sin regenerar los gráficos.
"""

from sklearn.datasets import load_wine
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
from typing import List, Union
from matplotlib.figure import Figure
from pandas.core.frame import DataFrame

import matplotlib
matplotlib.use("Agg")
from pathlib import Path
ruta = Path(__file__).parent / "data" / "histograms_wine.pickle"


def create_histograms(df: DataFrame, features: List[str]) -> Figure:
    # Representamos 6 características en 2 filas y 3 columnas
    fig, axes = plt.subplots(nrows=2, ncols=3)
    
    # Dibujar un histograma por cada característica
    # axes.flatten() convierte la matriz de 2 × 3 en un array unidimensional con los 6 ejes
    for feature, ax in zip(features, axes.flatten()):
        sns.histplot(data=df, x=feature, hue="target", ax=ax)
        ax.set_title(feature)
    # Ajustar el diseño
    fig.tight_layout()
    
    # Devolver la figura completa
    return fig


def save_img_pickle(fig: Figure, filename: str) -> None:
    # Abrir archivo con wb(write binary)
    with open(filename, mode="wb") as archivo:
        # pickle.dump(objeto que queremos guardar, el archivo donde queremos almacenarlo)
        pickle.dump(fig, archivo)


def load_and_display_figure(filename: str) -> Figure:
    # Recuperar la figura que hemos guardado con rb (read binary)
    # Abrir el archivo
    with open(filename, mode="rb") as archivo:
        # Recuperar la figura
        objeto = pickle.load(archivo)
    # Mostrar la figura
    plt.show()
    # Devolver la figura
    return objeto
    


# Para probar el código, descomenta las siguientes líneas
if __name__ == "__main__":
    wine = load_wine()
    df_wine = pd.DataFrame(data=wine.data, columns=wine.feature_names)
    df_wine["target"] = pd.Categorical.from_codes(wine.target, wine.target_names)

    fig_histograms = create_histograms(df_wine, df_wine.columns[:6])
    is_saved =is_saved = save_img_pickle(fig_histograms, "python-b2-tema2-20251-aula2-AngelaCalzado/2f/data/histograms_wine.pickle")
    print("Figure saved:", is_saved)
    fig_loaded = load_and_display_figure("data/histograms_wine.pickle")
    plt.show()
