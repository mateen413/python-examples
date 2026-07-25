def show(n):
    if(n == 23):
        return
    
    print(n)
    show(n-1)
show(30)           

def show(a):
    print(a)
show(3)

def show(n):
    if(n == 10):
        return
    
    print(n)
    show(n-1)
    
    print("END")
show(15)       # this is called recursion.
