print("Métodos de envío")
print("GET")
print("POST")
print("PUT")
print("DELETE")
print("SALIR")

opc = input("Ingrese una opción: ").upper()   # convierte a MAYÚSCULAS

match opc:
    case "GET":
        print("nnnn")
    case "POST":
        print("mmm")
    case "PUT":
        print("xx")
    case "DELETE":
        print("jj")
    case "SALIR":
        print("Saliendo del programa...")
    case _:
        print("Opción no válida")
