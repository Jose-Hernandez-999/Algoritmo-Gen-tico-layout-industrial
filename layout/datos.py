from clases.departamento import Departamento

produccion = [
    Departamento('P1', 'Producción',     41.5552, 0),
    Departamento('C1', 'Cocción',        6.6795,  1),
    Departamento('A1', 'Almacenamiento', 25.2095, 2),
    Departamento('O1', 'Oficina',        11.1112, 3),
    Departamento('A2', 'Almacén gaseosa',4.42,    4)
    ]

restaurante = [
    Departamento('C12','Cocina',    34.1648,  5),
    Departamento('M1', 'Comedor 1', 35.937,   6),
    Departamento('M2', 'Comedor 2', 47.0744,  7),
    Departamento('M3', 'Comedor 3', 13.94,    8)
    ]

largo_produccion = 30
largo_restaurante = 14
distancia_instalaciones = 43
relacion_aspecto_maxima = 4

matriz_flujos = [
    [ 0, 45, 45, 0, 0, 135, 0, 0, 0 ],
    [ 90, 0, 0, 0, 0, 0, 0, 0, 0 ],
    [ 135, 80, 0, 0, 0, 10, 0, 0, 0 ],
    [ 1, 1, 1, 0, 1, 1, 1, 1, 1 ],
    [ 0, 0, 0, 0, 0, 40, 0, 0, 0 ],
    [ 0, 0, 15, 0, 0, 0, 90, 75, 45 ],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ],
    [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
    ]