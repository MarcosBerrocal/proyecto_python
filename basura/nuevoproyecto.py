def menu_opciones():
    print("Elige una opcion")
    print("0: Salir")
    print("1: Depositar dinero")
    print("2: Retirar dinero")
    print("3: Transferir dinero")

def opcion_es_valida(input_usuario):
    opciones_validas = {0, 1, 2, 3}
    try:
        opcion = int(input_usuario)
        return opcion in opciones_validas
    except ValueError:
        return False
    
def cantidad_es_valida():
    try:
        opcion = float(input_usuario)
        return opcion >= 0
    except ValueError:
        return False




