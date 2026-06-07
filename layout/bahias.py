def generar_bahias(departamentos, quiebres):
        
        bahias = []
        bahia_actual = []   
        for i in range(len(departamentos)):
            bahia_actual.append(departamentos[i])
            if i < len(quiebres) and quiebres[i] == 1:
                bahias.append(bahia_actual)
                bahia_actual = []
        if bahia_actual:
            bahias.append(bahia_actual)
        return bahias