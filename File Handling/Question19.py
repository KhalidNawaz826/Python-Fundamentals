with open("StatesANC.txt",'r') as file:
    stateList = []
    for line in file:
        line = line.rstrip().split(',')
        if line[0][0] == line[-1][0]:
            state = line[0] + ' ' + line[-1]
            stateList.append(state)

for item in stateList:
    print(item)