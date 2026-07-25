def calc_sum(n):
    if(n == 0):
        return 0
    return calc_sum(n-1) + n
sum = calc_sum(5) 
print(sum)

def calc_sum(n):
    if(n == 1):
        return 1
    return calc_sum(n-1) * n
sum = calc_sum(3) 
print(sum)

