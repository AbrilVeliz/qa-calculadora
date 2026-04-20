def pedir_opcion():
    print("Calculadora")
    print("Opciones:")
    print("1.Sumar")
    print("1.Restar")
    print("3.Multiplicar")
    print("4.Dividir")
    
    opcion = input("Elije una opción del 1 al 4:")
    
    #captura de errores a traves de acciones. Diccionario:
    opcion_valida = {
        "1": "Sumar",
        "2": "Restar",
        "3": "Multiplicar",
        "4": "Dividir"
    }
    try:
        opcion_valida [opcion]
    except KeyError: #si la opcion no está dentro del diccionario
        print("Elegi una opción válida (1-4)")
    
    return opcion


def pedir_numero(mensaje): #value error practica
    while True:
        try:
            #solo cuando llame al numero retorne el valor
            return float(input(mensaje)) #Se ejecuta hasta que se cumpla
        except ValueError:
                print("Ingrese un número válido")
    