#8.DOW 
# Write a program that determines the best and worst performing stock(s) in 
#2013 with regards to percentage growth. See Fig. 5.14.



file = open("DOW.txt",'r')
companyList = [line.rstrip() for line in file]
growthPercent = []
for company in companyList:
    data = company.split(',')
    data[4] = eval(data[4])
    data[5] = eval(data[5])
    percent = ((data[5]-data[4])/data[4]) * 100
    percent = round(percent,2)
    data.append(percent)
    growthPercent.append(data)
growthPercent.sort(key=lambda company:company[-1],reverse=True)
highestGrowthcompany = growthPercent[0][0]
lowestGrowthcompany = growthPercent[-1][0]
highestGrowth = growthPercent[0][-1]
lowestGrowth = growthPercent[-1][-1]
print("Best performing Stock: ",highestGrowthcompany," ",highestGrowth)
print("Worst Performing Stock: ",lowestGrowthcompany," ",lowestGrowth)
    
