from clases.genoma import Genoma
from algoritmo.operadores import cruce
from algoritmo.operadores import mutacion
from algoritmo.seleccion import seleccion
from algoritmo.optimizador_lobo_gris import busqueda_local_gwo

class Poblacion:
    
    def __init__(self, tamaño_poblacion):
        self.genomas = []
        self.generacion = 0 
        self.mejor_genoma = None
        self.mejor_generacion = None
        self.tamaño_poblacion = tamaño_poblacion

        #visualizacion del algoritmo
        self.historial_algoritmo = []

    @classmethod
    def generar_poblacion(cls, tamaño):
        #crea un objto Poblacion el cual es una lista de objetos Genoma y las guarda en el atributo genomas
        # la cantidad de genomas depende de cls.tamaño
        poblacion = cls(tamaño)
        for _ in range(poblacion.tamaño_poblacion):
            genoma = Genoma.generar_genoma()
            genoma.calcular_fitness()
            poblacion.genomas.append(genoma)

        #for loop que itera sobre el fitness de los genomas de la poblacion y devuelve el que tenga el mejor fitness
        # empiieza iterando sobre el primer genoma de la pobalcion  
        mejor_genoma = poblacion.genomas[0]
        for genoma in poblacion.genomas:
            if genoma.fitness < mejor_genoma.fitness:
                mejor_genoma = genoma
        
        #se asigna el atributo de la clase .mejor_genoma con el genoma que tenga el mejor fitness el cual devuelve el for loop anterior
        #se asigna el atributo .mejor_generacion con la generacion del genoma que tenga el mejor fitness
        poblacion.mejor_genoma = mejor_genoma
        poblacion.mejor_generacion = poblacion.generacion

        poblacion.historial_algoritmo.append(poblacion.mejor_genoma.fitness)

        return poblacion
        
    def reemplazo(self, hijos):

        todos = self.genomas + hijos
        todos.sort(key = lambda genoma: genoma.fitness)
        self.genomas = todos[:self.tamaño_poblacion]

                        
    def actualizar_mejor(self):
        
        mejor_generacion_actual = self.genomas[0]
        if mejor_generacion_actual.fitness < self.mejor_genoma.fitness:
            self.mejor_genoma = mejor_generacion_actual
            self.mejor_generacion = self.generacion
         
    def ciclo_generacional(self, max_generaciones):

        while self.generacion < max_generaciones:
            padres = seleccion(self.genomas, self.tamaño_poblacion)

            hijos = []
            for i in range(0, len(padres)-1, 2):
                hijo = cruce(padres[i], padres[i+1])
                mutacion(hijo)
                hijo.calcular_fitness()
                hijos.append(hijo)
            
            self.reemplazo(hijos)
            busqueda_local_gwo(self.genomas)
            self.actualizar_mejor()

            self.historial_algoritmo.append(self.mejor_genoma.fitness)
        
            self.generacion += 1

            if self.generacion % 10 == 0:
                print(self.generacion)
                print(self.mejor_genoma)

        return self.mejor_genoma

    
    def __repr__(self):

        mejor_fitness_txt = round(self.mejor_genoma.fitness, 3)
        mejor_generacion_txt = self.mejor_generacion
        mejor_genoma_txt = str(self.mejor_genoma)
    
        return f"""
        ===================
        POBLACION:
        ===================
        Generacion Actual: {self.generacion}
        Tamaño Poblacion : {self.tamaño_poblacion}
        -------------------
        Mejor_fitness : {mejor_fitness_txt}
        Encontrado en iteracion/generacion: {mejor_generacion_txt}
        -------------------
        MEJOR GENOMA:
        {mejor_genoma_txt}
        -------------------
        """ 