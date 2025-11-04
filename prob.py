alturafin=0
edadfin=0
cantidad=int (input("de cuantas personas se solicitan los datos"))
if cantidad>=0:
    for i in range (1,cantidad+1):
        print("solicitando los datos de la perona")
        nombre=str(input("ingrese su nombre"))    
        edad=int(input("ingrese su edad"))
        altura=float(input("ingrse su altura"))
        alturafin+=altura
        edadfin+=edad
    promedad=edadfin/ cantidad
    promaltura=alturafin/cantidad
    
    if promedad < 15 and promaltura < 1.55 :
        print("el promedio de la edad fue ", promedad,"el promedio de la altura fue ",promaltura)
    elif promedad > 15 and promaltura > 1.68 :
        print("su promedio de altura fue",promaltura,"su promedio de edad fue",promedad)
    else :
        print("su promedio de altura fue",promaltura,"su promedio de edad fue",promedad)

else : print("error")
    