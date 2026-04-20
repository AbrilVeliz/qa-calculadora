#importar funciones especificas desde una carpeta.
from calculadora.utils import pedir_opcion, pedir_numero
from calculadora.operaciones import sumar, restar, multiplicar, dividir
while True:
    opcion = pedir_opcion() #retorna el valor de la opcion del 1 al 4
 
    num1 =  pedir_numero("Ingrese primer numero: ")
    num2 = pedir_numero("Ingrese segundo numero: ") #llamo a la funcion que contiene el input y el float
    
    match opcion:
        case "1":
            print("Resultado: ", sumar(num1, num2))
        case "2":
            print("Resultado: ", restar(num1, num2))
        case "3":
            print("Resultado: ", multiplicar(num1, num2))
        case "4":
            print("Resultado: ", dividir(num1, num2))
            
    
    otra = input("Queres hacer otra operación? si / no: ")
    if otra != "si":
        print("Hasta luego.")
        break
            