"""
Enunciado:
Desarrolla un conjunto de funciones para entrenar un modelo de clasificación y visualizar tanto las fronteras de
decisión como la matriz de confusión, utilizando bibliotecas como Matplotlib, Numpy, y Scikit-learn.

Funciones a desarrollar:
    - create_meshgrid(X, resolution=0.02) -> (np.ndarray, np.ndarray)
     Descripción: 
     Genera un mallado (meshgrid) a partir de los datos de entrada X. Este mallado se utiliza luego para visualizar
     las fronteras de decisión del modelo. 
     Parámetros: 
        X (np.ndarray): Datos de entrada. resolution (float): Resolución del mallado.

    - plot_decision_boundaries(ax, X, y, classifier, resolution=0.02) -> matplotlib.axes._axes.Ax
     Descripción: 
     Utiliza el mallado creado por create_meshgrid y colorea las regiones según las predicciones del clasificador.
     Parámetros: 
        ax (matplotlib.axes._axes.Ax): Eje donde se dibujará.
        X (np.ndarray): Datos de entrada. 
        y (np.ndarray): Etiquetas verdaderas.
        classifier: Modelo clasificador entrenado.
        resolution (float): Resolución del mallado.

    - plot_confusion_matrix(ax, y_true, y_pred, classes) -> matplotlib.axes._axes.Ax
    Descripción:
    Genera y visualiza la matriz de confusión para evaluar el rendimiento del modelo clasificador, mostrando las
    instancias correctamente y erróneamente clasificadas entre las diferentes clases. 
    Parámetros:
        ax (matplotlib.axes._axes.Ax): Eje donde se dibujará. y_true 
        (np.ndarray): Etiquetas verdaderas. y_pred 
        (np.ndarray): Etiquetas predichas. classes 
        (List[str]): Nombres de las clases.

    - train_and_visualize(X, y) -> (np.ndarray, np.ndarray, np.ndarray, np.ndarray, classifier)
    Descripción:
    Entrena un clasificador k-NN con los datos de entrenamiento 'X' y 'y', y devuelve los conjuntos de entrenamiento
    y prueba, junto con el clasificador entrenado. El parámetro de 'weights' debe ser 'uniform' y el de 'metric' será
    'minkowski'.
    Parámetros:
        X (np.ndarray): Datos de entrada
        y (np.ndarray): Etiquetas

Ejemplo:
    X_train, X_test, y_train, y_test, classifier = train_and_visualize(X, y)

Salida Esperada:
- Una visualización de las áreas donde el modelo predice cada clase, mostrando la habilidad del clasificador para
separar las clases.
- Una matriz de confusión que resume las predicciones correctas e incorrectas, permitiéndote evaluar cuán bien funciona
el modelo.
"""


from matplotlib.colors import ListedColormap
import matplotlib.pyplot as plt
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay


def create_meshgrid(X, resolution=0.02):
# Obtener los límites de los datos de la primera característica (eje X)
    # y ampliar ligeramente el rango utilizando resolution
    x_min = np.min(X[:, 0]) - resolution
    x_max = np.max(X[:, 0]) + resolution

    # Obtener los límites de los datos de la segunda característica (eje Y)
    # y ampliar ligeramente el rango utilizando resolution
    y_min = np.min(X[:, 1]) - resolution
    y_max = np.max(X[:, 1]) + resolution
    
    # Crear los rangos de valores: np.arange(inicio, fin, paso)
    x_range = np.arange(x_min, x_max, resolution)
    y_range = np.arange(y_min, y_max, resolution)
    
    # Crear cuadrícula de coordenadas con meshgrid
    xx, yy = np.meshgrid(x_range, y_range)
    
    # Devolver los dos arrays de coordenadas
    return xx, yy


def plot_decision_boundaries(ax, X, y, classifier, resolution=0.02):
    # 1. Crear la cuadrícula llamando a create_meshgrid
    ## xx, yy son las coordenadas de nuestra cuadrícula
    xx, yy = create_meshgrid(X, resolution)
    
    # 2. Preparar los puntos para las predicciones
    # classifier.predict() espera recibir los datos en forma de matriz 
    # donde cada fila representa una observación y cada columna una característica
    # xx e yy son matrices bidimensionales
    # 2.1 convertir xx e yy en arrays unidimensionales para después combinarlos como columnas
    # np.c_ concatena arrays como columnas
    # .ravel() convierte una matriz en un array unidimensional
    ## datos contiene todas las coordenadas organizadas en filas y columnas
    datos = np.c_[xx.ravel(), yy.ravel()]
    
    # 3. Realizar las predicciones
    ## z es la clase que el clasificador predice para cada punto de la cuadrícula
    Z = classifier.predict(datos)
    
    # 4. Representar las regiones de decisión
    # ax.contourf() permite representar regiones de un plano utilizando diferentes colores
    # pero necesita que tenga la misma estructura bidimensional que nuestra cuadrícula
    # utilizamos .reshape() para que Z tenga las mismas dimensiones que xx
    Z = Z.reshape(xx.shape)
    ax.contourf(xx, yy, Z, cmap = ListedColormap(["red", "green", "blue"]))
    
    # 5. Representar los datos reales
    # Ahora mismo estamos viendo las regiones que predice el clasificador, pero no los puntos originales de nuestro conjunto de datos. 
    # Queremos superponerlos para comprobar cómo se distribuyen las flores dentro de esas regiones
    # Z clasificación que hace el modelo vs y clasificación real de las observaciones
    ax.scatter(X[:, 0], X[:, 1], c = y, cmap = ListedColormap(["red", "green", "blue"]))
    
    # 6. Añadir leyenda y etiquetas
    ax.set_xlabel("Sepal length (cm)")
    ax.set_ylabel("Sepal width (cm)")
    ax.set_title("Decision Boundaries")

    return ax


def plot_confusion_matrix(ax, y_true, y_pred, classes):
    # La matriz de confusión nos permite comparar las etiquetas reales con las predicciones del clasificador.
    # 1. Calcular la matriz
    # confusion_matriz devuelve una matriz con el número de aciertos y errores para cada combinación de clases
    cm = confusion_matrix(y_true, y_pred)
    
    # 2. Visualizar la matriz de confusión
    # 2.1. crear el objeto de visualización. display_labels los nombres de las clases que queremos mostrar en los ejes
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=classes)
    # 2.2. Indicamos en qué eje queremos dibujar la matriz de confusión
    disp.plot(ax=ax)
    
    ax.set_title("Confusion Matrix")
    
    return ax


def train_and_visualize(X, y):
    # Dividir los datos en entrenamiento y prueba.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=80)
    
    # Crear el clasificador k-NN
    modelo = KNeighborsClassifier(n_neighbors=5, weights="uniform", metric = "minkowski")
    
    # Entrenar el clasificador
    modelo.fit(X_train, y_train)
    
    return X_train, X_test, y_train, y_test, modelo


# Para probar el código, descomenta las siguientes líneas
if __name__ == "__main__":
    iris = datasets.load_iris()
    X = iris.data[:, :2]
    y = iris.target

    X_train, X_test, y_train, y_test, classifier = train_and_visualize(X, y)

    fig, axs = plt.subplots(1, 2, figsize=(12, 5))
    plot_decision_boundaries(axs[0], X_train, y_train, classifier)
    plot_confusion_matrix(
        axs[1], y_test, classifier.predict(X_test), classes=iris.target_names
    )

    plt.tight_layout()
    plt.show()
