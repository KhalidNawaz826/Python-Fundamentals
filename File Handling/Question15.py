file = open("Gifts.txt",'r')
itemsList = []
nbr = int(input("Enter a number b/w 1 and 12: "))
for i in range(nbr):
    itemsList.append(file.readline().rstrip().split(','))
DayPrice = 0
for item in itemsList:
    number = eval(item[0])
    price = eval(item[2])
    DayPrice += (number * price)
print(f"Cost for Day {nbr}",round(DayPrice,2))
total = 0
for i in range(nbr):
    for j in range(i+1):
        number = eval(itemsList[j][0])
        price = eval(itemsList[j][2])
        total += (number * price)
    
print(f"Total cost for the first {nbr} days: ",round(total,2))