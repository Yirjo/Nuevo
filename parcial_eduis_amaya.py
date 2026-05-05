#Nombre: Eduis Guillermo Amaya Moscote
class Item:
    def __init__(self, nombre, peso):
        self.nombre = nombre
        self.peso = peso


class Guerrero:
    def __init__(self, nombre, fuerza, agilidad):
        self.nombre = nombre
        self._fuerza = None
        self._agilidad = None
        self.inventario = []

        self.fuerza = fuerza
        self.agilidad = agilidad

    @property
    def fuerza(self):
        return self._fuerza

    @fuerza.setter
    def fuerza(self, valor):
        if 1 <= valor <= 100:
            self._fuerza = valor
        else:
            raise ValueError("La fuerza debe estar entre 1 y 100")

    @property
    def agilidad(self):
        return self._agilidad

    @agilidad.setter
    def agilidad(self, valor):
        if 1 <= valor <= 100:
            self._agilidad = valor
        else:
            raise ValueError("La agilidad debe estar entre 1 y 100")

    def agregar_item(self, item):
        self.inventario.append(item)

    def peso_actual(self):
        return sum(item.peso for item in self.inventario)

    def capacidad(self):
        return self.fuerza * 5

    def sobrecargado(self):
        return self.peso_actual() > self.capacidad()

    def daño(self):
        return self.fuerza * 2 + self.agilidad * 0.5

    def velocidad(self):
        if self.sobrecargado():
            return 0
        return self.agilidad * 3 - self.peso_actual() * 0.2

    def atacar(self):
        if self.sobrecargado():
            return f"[ataque] {self.nombre} no puede atacar porque está sobrecargado."
        return f"[ataque] {self.nombre} ataca causando {self.daño()} de danio."


g = Guerrero (" Kvothe ", fuerza =20 , agilidad =15)
g . agregar_item ( Item (" Espada ", 8) )
g . agregar_item ( Item (" Armadura ", 90) )
print ( g . sobrecargado () )
print ( g . atacar () )
print ( g . velocidad () )
g . fuerza = 25 # usa el setter , aumenta capacidad
print ( g . capacidad () )
print ( g . sobrecargado () )
print ( g . atacar () )
g . fuerza = 150


