#Nombre: Eduis Guillermo Amaya Moscote
class Empleado:
    def __init__(self,nombre:str,sueldo_base:float):
        self.nombre=nombre
        self.sueldo_base=sueldo_base

    def calcular_sueldo(self):
        return self.sueldo_base

    def __str__(self):
        return f"{self.nombre} - sueldo:${self.calcular_sueldo}"

class Gerente(Empleado):
    def __init__(self,nombre,sueldo_base,bono):
        super().__init__(nombre,sueldo_base)
        self.bono=bono

    def calcular_sueldo(self):
        return self.sueldo_base + self.bono

class Vendedor(Empleado):
    def __init__(self,nombre,sueldo_base,ventas,comision):
        super().__init__(nombre,sueldo_base)
        self.ventas = ventas
        self.comision=comision

    def calcular_sueldo(self):
        return self.sueldo_base + (self.ventas * self.comision)
    
class Nomina:
    def __init__(self):
        self.empleados=[]
    def agregar(self,emp:Empleado):
        self.empleados.append(emp)

    def total_nomina(self):
        return sum(e.calcular_sueldo() for e in self.empleados)
    
    def reporte (self):
        for e in self.empleados:
            print(e)

n = Nomina ()
n . agregar ( Empleado ("Ana ", 3000) )
n . agregar ( Gerente (" Luis ", 4000 , 1500) )
n . agregar ( Vendedor (" Maria ", 2500 , 50000 , 0.05) )
n . reporte ()
print ( n . total_nomina () )
