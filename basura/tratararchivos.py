contenidos = ["contenido1", "contenido2", "contenido3", "contenido4", "contenido5"]

try:
    with open('nuevo_archivo.txt', 'r') as file:
        contenido = file.read()
        for contenido in contenidos:
            file.write(contenido)
    
except (FileNotFoundError):
    print("El archivo no existe")
    with open('nuevo_archivo.txt', 'a', encoding='UTF-8') as archivo:
        archivo.write("Contenido añadido al archivo.")