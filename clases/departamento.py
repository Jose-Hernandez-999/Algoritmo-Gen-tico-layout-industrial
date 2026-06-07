class Departamento:

    def __init__(self, codigo, nombre, area, indice):
        self.codigo = codigo
        self.nombre = nombre
        self.area = area
        self.indice = indice
        self.ancho = None
        self.alto =  None
        self.centroide_x = None
        self.centroide_y = None

    def __repr__(self):

        if self.ancho is None:
            ancho_dp = '---'
        else:
            ancho_dp = round(self.ancho, 3)

        if self.alto is None:
            alto_dp = '---'
        else:
            alto_dp = round(self.alto, 3)
            
        if self.centroide_x is None:
            centroide_x_dp = '---'
        else:
            centroide_x_dp = round(self.centroide_x, 3)
        
        if self.centroide_y is None:
            centroide_y_dp = '---'
        else:
            centroide_y_dp = round(self.centroide_y, 3)
            
        return f"""
        Depto({self.codigo} | area: {self.area} | ancho: {ancho_dp} | alto: {alto_dp}
        centroide_x: {centroide_x_dp} | centroide_y: {centroide_y_dp})"""