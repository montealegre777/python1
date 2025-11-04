edad= int (input("ingrese su edad "))
for edad in range (1,edad+1):
    print("ah cumplido",edad)
    
    if edad>=18 :
        print("es mayor de edad")
        
    elif edad<18:
        print("es menor de 18")
    