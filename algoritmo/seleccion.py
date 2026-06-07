import random

def seleccion(genomas, tamaño_poblacion, k=3):
        #iteramos sobre el largo de la poblacion elegiendo genomas aleatorias en grupos de 3 en 3
        #creamos una lista de los genomas seleccionados al azar con random.sample
        padres = []
        for _ in range(tamaño_poblacion):
            candidatos = random.sample(genomas, k)
            #hacemos una comparacion de fitness de los genomas y agregamos a padres solo los mejores
            ganador = candidatos[0]
            for candidato in candidatos:
                if candidato.fitness < ganador.fitness:
                    ganador = candidato
                    padres.append(ganador)
            return padres