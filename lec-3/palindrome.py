list1 = [1,2,3,2,1]
list2 = [3,4,5,2]
copy_list2 = list2.copy()
copy_list2.reverse()
if(copy_list2 == list2):
    print("palindrome")
else:
    print("Not palindrome")
