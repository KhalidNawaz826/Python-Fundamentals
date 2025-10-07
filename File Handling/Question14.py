file = open("Justices.txt",'r')
symbol = input("Enter the State Abbrevation: ")
finalList = []
for item in file:
    data = item.rstrip().split(',')
    data[-1] = eval(data[-1])
    data[-2] = eval(data[-2])
    years = data[-1] - data[-2]
    data.remove(data[-1])
    data[-1]=years
    data[2] = data[2].split(' ')
    data[2] = data[2][-1]
    if data[3] == symbol:
        finalList.append(data)
file.close()
finalList.sort(key=lambda item:item[-2],reverse=False)
print("{0:<20}{1:<20}{2:<10}".format("Justice","Appointing Pres","Yrs served"))
for justice in finalList:
    name = justice[0] + ' ' + justice[1]
    print("{0:<20}{1:<24}{2:<10}".format(name,justice[2],justice[-1]))
