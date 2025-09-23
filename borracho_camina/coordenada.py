
class Coordenada:

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def mover(self, delta_x, delta_y, delta_z):
        return Coordenada(self.x + delta_x, self.y + delta_y, self.z + delta_z)

    def distancia(self, otra_coordenada):
        delta_x = self.x - otra_coordenada.x 
        delta_y = self.y - otra_coordenada.y 
        delta_z = self.z - otra_coordenada.z    

        return (delta_x**2 + delta_y**2 + delta_z**2)**0.5