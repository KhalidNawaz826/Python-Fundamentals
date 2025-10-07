file = open("DOW.txt",'r')
companyList = [line.rstrip() for line in file]
sortedList = []
for item in companyList:
    data = item.split(',')
    data[5]=eval(data[5])
    sortedList.append(data)
sortedList.sort(key=lambda data:data[5],reverse=False)
print("{0:20}{1:<10}{2:<20}".format("Company","Symbol","Price on 12/31/2013"))
for i in range(5):
    print("{0:20}{1:<10}${2:<20}".format(sortedList[i][0],sortedList[i][1],sortedList[i][5]))