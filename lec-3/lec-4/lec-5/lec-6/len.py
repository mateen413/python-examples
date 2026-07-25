list = [1,3,2,5,4,5,4]
def calc_len(list):

    print(len(list))
calc_len(list)    


list = [1,3,2,5,4,5,4]
def print_list(list):
    print(list)
print_list(list)    

heros = ["ali","salman","mateen","amir"]
def print_heros(heros):
    print_heros(heros[0], end="\n")
    print_heros(heros[1], end="\n")
    print_heros("heros")
