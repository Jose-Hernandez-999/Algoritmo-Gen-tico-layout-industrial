from layout.datos import largo_produccion
from layout.datos import largo_restaurante

def calcular_anchos_altos(bahias_produccion, bahias_restaurante):
        
        #produccion
        for bahia in bahias_produccion:
            suma_areas = 0
            for depto in bahia:
                suma_areas += depto.area
            ancho_bahia = suma_areas/largo_produccion

            for depto in bahia:
                depto.ancho = ancho_bahia
                depto.alto = depto.area/ancho_bahia
        
        #restaurante
        for bahia in bahias_restaurante:
            suma_areas = 0
            for depto in bahia:
                suma_areas += depto.area
            ancho_bahia = suma_areas/largo_restaurante

            for depto in bahia:
                depto.ancho = ancho_bahia
                depto.alto = depto.area/ancho_bahia