from layout.datos import produccion
from layout.datos import restaurante
from layout.bahias import generar_bahias
from layout.dimensiones import calcular_anchos_altos
from layout.centroides import calcular_centroides
from layout.funcion_fitness import calcular_costo
from layout.funcion_fitness import calcular_penalizacion

import random
import copy

class Genoma:

    def __init__(self, deptos_produccion, quiebres_produccion, 
                       deptos_restaurante, quiebres_restaurante, fitness = None):

        self.deptos_produccion = deptos_produccion
        self.deptos_restaurante = deptos_restaurante
        self.quiebres_produccion = quiebres_produccion
        self.quiebres_restaurante = quiebres_restaurante
        self.fitness = fitness

    @classmethod
    def generar_genoma(cls):

        permutacion_produccion = random.sample(produccion, len(produccion))
        permutacion_produccion = [copy.deepcopy(d) for d in permutacion_produccion]
        quiebres_produccion = [random.randint(0,1) for _ in range(len(produccion)-1)]
        
        permutacion_restaurante =  random.sample(restaurante, len(restaurante))
        permutacion_restaurante = [copy.deepcopy(d) for d in permutacion_restaurante]
        quiebres_restaurante = [random.randint(0,1) for _ in range(len(restaurante)-1)]
            
        return  cls(permutacion_produccion, quiebres_produccion, permutacion_restaurante, quiebres_restaurante)


    def calcular_fitness(self):
        
        bahias_prod = generar_bahias(
            self.deptos_produccion, 
            self.quiebres_produccion
        )

        bahias_rest = generar_bahias(
            self.deptos_restaurante, 
            self.quiebres_restaurante
        )
    
        calcular_anchos_altos(bahias_prod, bahias_rest)
        calcular_centroides(bahias_prod, bahias_rest)
        
        mhc = calcular_costo(self)
        self.fitness = calcular_penalizacion(self, mhc)
    
    def __repr__(self):

        codigos_prod = []
        for depto in self.deptos_produccion:
            codigos_prod.append(depto.codigo)
    
        bahias_prod = generar_bahias(self.deptos_produccion, 
        self.quiebres_produccion)

        texto_bahias_prod = ''
        for i, bahia in enumerate(bahias_prod):
            texto_bahias_prod += f" bahia {i+1}:\n"
            for depto in bahia:
                texto_bahias_prod += f"     {depto}\n"

        
        codigos_rest = []
        for depto in self.deptos_restaurante:
            codigos_rest.append(depto.codigo)

        bahias_rest = generar_bahias(self.deptos_restaurante, 
        self.quiebres_restaurante)

        texto_bahias_rest = ''
        for i, bahia in enumerate(bahias_rest):
            texto_bahias_rest += f"bahia {i+1}:\n"
            for depto in bahia:
                texto_bahias_rest += f"{depto}\n"

        if self.fitness is None:
            fitness_txt = "sin evaluar"
        else:
            fitness_txt = round(self.fitness, 3)

        return f"""
        PRODUCCION-----------
        permutacion: {codigos_prod}
        quiebres:    {self.quiebres_produccion}
        bahias:      {texto_bahias_prod}
        RESTAURANTE----------
        permutacion: {codigos_rest}
        quiebres:    {self.quiebres_restaurante}
        bahias:      {texto_bahias_rest}
        FITNESS--------------

        {fitness_txt}
        ---------------------
        """