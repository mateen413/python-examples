list = [1,4,9,16,25,36,49,64,81,100]
idx =  0
while idx < len(list):
    print(list[idx])
    idx  = idx + 1



    tuple = (1,4,9,16,25,36,49,64,81,100)
    x = 100
    i  = 0
    while i <len(tuple):
        if(tuple[i] == x):
            print("found at idx" , i)
            i +=1