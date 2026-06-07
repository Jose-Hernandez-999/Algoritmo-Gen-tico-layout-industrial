import random 
import copy 

def busqueda_local_gwo(genomas, n_iteraciones = 10, theta = 0.4):
    #busqueda de nuevas soluciones 
    alfa = genomas[0] 
    beta = genomas[1]
    delta = genomas[2]

    for lider in [alfa, beta, delta]:
        tamaño_movimientos_prod = max(1, int(len(lider.deptos_produccion) * theta))
        tamaño_movimientos_rest = max(1, int(len(lider.deptos_restaurante) * theta))

        for _ in range(n_iteraciones):
            vecino = copy.deepcopy(lider)
            pos_prod = random.randint(0,len(vecino.quiebres_produccion)-1)
            pos_rest = random.randint(0,len(vecino.quiebres_restaurante)-1)

            #para produccion
            for _ in range(tamaño_movimientos_prod):
                if random.random() < 0.5:   
                    i = random.randint(0, len(vecino.deptos_produccion)-1)
                    j = random.randint(0, len(vecino.deptos_produccion)-1)
                    vecino.deptos_produccion[i], vecino.deptos_produccion[j] = \
                    vecino.deptos_produccion[j], vecino.deptos_produccion[i]

                elif vecino.quiebres_produccion[pos_prod] == 0:
                    vecino.quiebres_produccion[pos_prod] = 1
                else:
                    vecino.quiebres_produccion[pos_prod] = 0

            #para restaurante
            for _ in range(tamaño_movimientos_rest):
                if random.random() < 0.5:
                    k = random.randint(0, len(vecino.deptos_restaurante)-1)
                    l = random.randint(0, len(vecino.deptos_restaurante)-1)
                    vecino.deptos_restaurante[k], vecino.deptos_restaurante[l] = \
                    vecino.deptos_restaurante[l], vecino.deptos_restaurante[k]

                elif vecino.quiebres_restaurante[pos_rest] == 0:
                    vecino.quiebres_restaurante[pos_rest] = 1
                else:
                    vecino.quiebres_restaurante[pos_rest] = 0

                
            vecino.calcular_fitness()

            if vecino.fitness < lider.fitness:
                for i in range(len(genomas)):
                    if genomas[i] is lider:
                        genomas[i] = vecino
                        break
                lider = vecino
            
    #---------------------------------------------
    #COMPORTAMIENTO DE ATAQUE
    for lider in [beta, delta]:
        #COMPORTAMIENTO PARA PRODUCCION
        for i in range(len(lider.deptos_produccion)):
            if lider.deptos_produccion[i].codigo != alfa.deptos_produccion[i].codigo:
                vecino = copy.deepcopy(lider)

                codigo_buscado_produccion = alfa.deptos_produccion[i].codigo
                for j in range(len(vecino.deptos_produccion)):
                    if vecino.deptos_produccion[j].codigo == codigo_buscado_produccion:
                        posicion_j = j
                        break
                vecino.deptos_produccion[i], vecino.deptos_produccion[posicion_j] = \
                vecino.deptos_produccion[posicion_j], vecino.deptos_produccion[i]

                vecino.calcular_fitness()
                if vecino.fitness < lider.fitness:
                    for k in range(len(genomas)):
                        if genomas[k] is lider:
                            genomas[k] = vecino
                            break
                    lider = vecino

        #COMPORTAMIENTO PARA RESTAURANTE
        for i in range(len(lider.deptos_restaurante)):
            if lider.deptos_restaurante[i].codigo != alfa.deptos_restaurante[i].codigo:
                vecino = copy.deepcopy(lider)

                codigo_buscado_restaurante = alfa.deptos_restaurante[i].codigo
                for j in range(len(vecino.deptos_restaurante)):
                    if vecino.deptos_restaurante[j].codigo == codigo_buscado_restaurante:
                        posicion_j = j
                        break
                vecino.deptos_restaurante[i], vecino.deptos_restaurante[posicion_j] = \
                vecino.deptos_restaurante[posicion_j], vecino.deptos_restaurante[i]

                vecino.calcular_fitness()
                if vecino.fitness < lider.fitness:
                    for k in range(len(genomas)):
                        if genomas[k] is lider:
                            genomas[k] = vecino
                            break
                    lider = vecino

