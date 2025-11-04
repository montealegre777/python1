animal= "eagle"
match animal:
    case "eagle" :
        print("ingrse ")
    case "eagle" | "no" :
        print("ingrse 2")
    case _:
        print("se comporta como el else")
        
        
method="post"
match method:
    case "get":
        print("nnnn")
    case "post":
        print("mmm") 
    case "put" :
        print("xx")
    case "delete":
        print("jj")
    case _: 
        print("else")
    