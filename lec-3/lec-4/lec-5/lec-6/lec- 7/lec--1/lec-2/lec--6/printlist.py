def print_list(list,idx=0):
    if(idx == (len(list))):
        return
    print(list[idx])
    print_list(list , idx+1)
name = ["mateen","ali","bobby",]
print_list(name)


def print_list(list,idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx + 1 )
name = ["gli","grandy","alto"]
print_list(name)    

    