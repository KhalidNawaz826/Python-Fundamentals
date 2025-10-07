stateAbbrev = input("Enter state abbrevation: ")
file = open("Colleges.txt",'r')
list = [item.rstrip().split(',') for item in file]
finalList = []
for item in list:
    if item[-2] == stateAbbrev.upper():
        item[-1] = eval(item[-1])
        finalList.append(item)
finalList.sort(key=lambda item:item[-1])
print(f"The last College built in {stateAbbrev.upper()} at {finalList[-1][-1]}: ")
print(f"{finalList[-1][0]}")