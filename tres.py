positivo=int (input("ingrese un entero positivo"))
while positivo<0 :
    print("numero invalido")
    positivo=int (input("ingrese un entero positivo"))
    
for i in range (1,positivo+1,2) :
    print(i,end=",")
    