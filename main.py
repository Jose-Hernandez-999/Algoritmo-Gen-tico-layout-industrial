from clases.poblacion import Poblacion

from visualización.graficar_layout import visualizar_layout
from visualización.graficar_genomas_algo import graficar_convergencia


poblacion = Poblacion.generar_poblacion(100)

mejor = poblacion.ciclo_generacional(200)

print(mejor)

visualizar_layout(mejor)

graficar_convergencia(poblacion)