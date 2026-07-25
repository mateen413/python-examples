def sum(n):
    if(n ==3):
        return 3
    return sum(n-1)+n
print(sum(4))