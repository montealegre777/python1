saldo=1000
print("menu de opciones : ")
while saldo >0 :
    print("1.consultar saldo")
    print("2.depositar dinero")
    print("3.retirar dinero")
    print("4.salir")
    
    opc=int(input("ingrese una opcion"))
        
    if  opc==1:
            print("su saldo actual es",saldo)
    elif opc==2:
        deposito=int(input("cuánto dinero va a depositar"))
        saldo+=deposito
        print("su saldo actualizado es : ",saldo)
    elif opc==3 :
        retiro=int(input("cuanto dinero desea retirar"))
        if retiro> saldo :
            print("fondos insuficientes")
        elif retiro <= saldo:
            saldo-=retiro
            print("retiro exitoso su saldo actual es : " ,saldo)
            
    elif opc==4 :
        print("gracias por usar el cajero")
        
   
    else:
        print("opcion invalida , digite una opcion del menu")
    