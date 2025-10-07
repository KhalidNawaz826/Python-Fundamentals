name = input("Enter the president name: ")
file = open("Justices.txt",'r')
justicesList = []
for item in file:
    data = item.rstrip().split(',')
    if name == data[2]:
        data[-2] = eval(data[-2])
        data[-1] = eval(data[-1])
        if data[-1]==0:
            duration = 2025 - data[-2]
        else:
            duration = data[-1] - data[-2]
        data.remove(data[-1])
        data[-1] = duration
        justicesList.append(data)
justicesList.sort(key=lambda data:data[-1],reverse=True)
print("Justices Appointed: ")
for item in justicesList:
    print("  ",item[0],'',item[1])