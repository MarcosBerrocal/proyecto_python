import json

class Persona:
    #cada persona tiene un nombre y una cantidad de dinero
    def __init__(self, nombre, dinero):
        self.__nombre = nombre
        self.__dinero = dinero
    
    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def dinero(self):
        return self.__dinero
    
    @nombre.setter
    def nombre(self, nombre):
        this.__nombre = nombre
    
    @dinero.setter
    def dinero(self, dinero):
        this.__dinero = dinero

    def __str__(self):
        return "Nombre: " + self.nombre + ", Dinero: " + str(self.dinero)

    #representa persona como diccionario
    def to_dict(self):
        return {
            "nombre" : self.nombre,
            "dinero" : self.dinero
        }
    
    #representa diccionario como persona
    @classmethod
    def from_dict(cls, datos):
        persona = cls(datos["nombre"], datos["dinero"])
        return persona
    
    # recibe una lista de personas y las guarda en el fichero de texto
    def guardar_personas_en_archivo(personas):
        nombre_archivo = "personas.txt"
        with open(nombre_archivo, "w") as archivo:
            personas_dict = [persona.to_dict() for persona in personas]
            json.dump(personas_dict, archivo, indent = 4)
    
    # devuelve la lista de las personas guardadas en el fichero de texto
    def extraer_personas_de_archivo():
        nombre_archivo = "personas.txt"
        with open(nombre_archivo, "r") as archivo:
            personas_dict = json.load(archivo)
            return [Persona.from_dict(diccionario) for diccionario in personas_dict]

pepe = Persona("paco", 20)
ana = Persona("ana", 30)
personas = [pepe, ana]

Persona.guardar_personas_en_archivo(personas)
personas = Persona.extraer_personas_de_archivo()

for persona in personas:
    print(persona)



diccionario1 = {"nombre" : "paco", "dinero" : 20}
diccionario2 = {"nombre" : "pedro", "dinero" : 100}
lista_diccionarios = [diccionario1, diccionario2]
nombre_archivo = "personas.txt"

"""
with open(nombre_archivo, "w") as archivo:
    
    json.dump(diccionario1, archivo, indent = 4)
    json.dump(diccionario2, archivo, indent = 8)
    
    json.dump(lista_diccionarios, archivo, indent = 4)
"""



    