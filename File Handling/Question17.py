symbl = input("Enter state abbrevation: ")
with open("Colleges.txt",'r') as file:
    list = [item.rstrip().split(',') for item in file]
    sortList = []
    for item in list:
        if symbl.upper() == item[1]:
            sortList.append(item)
    sortList.sort(key=lambda data:data[0],reverse=False)
    for item in sortList:
        print(item[0],item[1],item[2])