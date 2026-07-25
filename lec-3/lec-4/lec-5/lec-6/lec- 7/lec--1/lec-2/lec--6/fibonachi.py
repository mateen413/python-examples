def fibonachi(idx):
    if (idx <= 1):
        return idx
    else:
        return(fibonachi(idx-1)+fibonachi(idx-2))
print(fibonachi(7))