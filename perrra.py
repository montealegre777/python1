total_not=0

estudiantes=int(input("ingrese el numero de estudiantes"))
if estudiantes > 0 :
    for i in range (1,estudiantes + 1 ):
   
        nombre=str(input("ingrese su nombre"))
        nota=float(input("ingrse su nota de 0 a 5"))
        
    promedio=nota/estudiantes
    print("el promedio de notas es",promedio)