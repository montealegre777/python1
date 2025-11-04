total_not=0

estudiantes=int(input("ingrese el numero de estudiantes"))
if estudiantes > 0 :
    for i in range (1,estudiantes + 1 ):
   
        nombre=str(input("ingrese su nombre"))
        nota=float(input("ingrse su nota de 0 a 5"))
        total_not+=nota
    promedio=total_not/estudiantes
    #print("el promedio de notas es",promedio)
    if promedio< 3.0 :
            print("el grupo esta reprobado")
    elif promedio >=3.0 and promedio < 4.5:
            print("El grupo tuvo un rendimiento bueno")
    elif promedio >=4.5 :
            print("Excelente rendimiento del grupo")
    else: 
        print("el numero debe ser mayor a 0")
            

    