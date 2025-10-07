file = open("Pioneers.txt",'r')
list = [pres.rstrip().split(',') for pres in file]
counter = 0
for pres in list:
    if counter == 4:
        print()
        counter = 0
    print(f"{pres[0]:25}",end='  ')
    counter+=1
name = input("\nEnter a name from the list above: ")
for pioneer in list:
    if pioneer[0].lower() == name.lower():
        print(pioneer[0], pioneer[1])

