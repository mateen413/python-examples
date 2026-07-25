def even_nums(num):
    print(num)
    if(num == 2):
        return 2 
    else:
        return even_nums(num-2)
even_nums(8)