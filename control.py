total_li=0


vehiculos=int(input("ingrese el numero de vehiculos que desea registrar"))

if vehiculos >0 :
    for i in range(1,vehiculos+1):
        placa=str(input("ingrese la placa del vehiculo"))
        li_gaso_consu=int(input("ingrese litros de gasolina consumidos durante la semana"))
        total_li +=li_gaso_consu
    promedio_total=total_li/vehiculos
    
    print("el promedio es ",promedio_total) 
if promedio_total < 20 :
     print("Consumo eficiente.")
elif promedio_total >=20 and promedio_total <40:
    print("Consumo moderado.")
elif promedio_total >=40 :
    print("Consumo alto, revise los vehículos.")
else:
    print("debe ser mayor a 0")
    