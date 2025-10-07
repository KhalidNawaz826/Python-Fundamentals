def findduplicates(list1,list2):
    set1 = set(list1)
    set2 = set(list2)
    set1.intersection(set2)
    return set1

list1 =[1,9,8,4,3,4,2]
list2 = [11,45,3,4,7,1,8]
print(findduplicates(list1,list2))