file = open("Justices.txt",'r')
finalList = []
for item in file:
    data = item.rstrip().split(',')
    data[-1] = eval(data[-1])
    data[-2] = eval(data[-2])
    if data[-2] <= 1980:
        finalList.append(data)
file.close()
finalList.sort(key=lambda item:item[-2],reverse=False)
print("{0:<20}{1:<24}".format("Justice","President"))
for justice in finalList:
    name = justice[0] + ' ' + justice[1]
    print("{0:<20}{1:<24}".format(name,justice[2]))
