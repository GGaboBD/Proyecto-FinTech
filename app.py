class Credito:
    def __init__(self, monto, tasa):
        self.monto = monto
        self.tasa = tasa
    def __str__(self): #La forma de tipo String del objeto
        return f"Credito(monto): ${self.monto}, tasa: {self.tasa*100}%"
    
class CLiente:
    def __init__(self, nombre, ingresos):
        self.nombre = nombre
        self.__ingresos = ingresos
        self.creditos = []

    def asignar_credito(self, credito):
        self.creditos.append(credito)
    
    def evaluar_riesgo(self):
        if self.__ingresos > 1000:
            return "Riesgo bajo - Aprobado"
        return "Riesgo Alto - Rechazado"




CL01 = CLiente("Ana Lopez", 2000)
CR01 = Credito(1000, 0.1)
CL01.asignar_credito(CR01)
print(CL01.creditos[0])


# Agregacion
# Asociacion
#algo mas
