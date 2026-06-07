from layout.datos import largo_produccion
from layout.datos import largo_restaurante

def calcular_centroides(bahias_produccion, bahias_restaurante):

        #calculo de centroides de produccion (el unico cambio es en la variable "largo" usada)
        borde_izq = 0
        for bahia in bahias_produccion:
            ancho_actual = bahia[0].ancho
            borde_sup = largo_produccion

            for depto in bahia:
                depto.centroide_x = borde_izq + ancho_actual/2
                depto.centroide_y = borde_sup - depto.alto/2
                borde_sup -= depto.alto
            
            borde_izq += ancho_actual

        #calculo de centroides en el restaurante
        borde_izq = 0
        for bahia in bahias_restaurante:
            ancho_actual = bahia[0].ancho
            borde_sup = largo_restaurante

            for depto in bahia:
                depto.centroide_x = borde_izq + ancho_actual/2
                depto.centroide_y = borde_sup - depto.alto/2
                borde_sup -= depto.alto          
                
            borde_izq += ancho_actual
