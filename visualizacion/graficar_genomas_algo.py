import matplotlib.pyplot as plt


def graficar_convergencia(poblacion):

    generaciones = range(len(poblacion.historial_algoritmo))

    plt.figure(figsize=(10, 5))

    plt.plot(generaciones, poblacion.historial_algoritmo, linewidth=2)

    plt.title("Convergencia del Algoritmo Genético")

    plt.xlabel("Generación")

    plt.ylabel("Fitness")

    plt.grid(True)

    plt.tight_layout()

    plt.show()