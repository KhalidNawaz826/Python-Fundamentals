file = open("DOW.txt",'r')
companyList = [line.rstrip() for line in file]
growthPercent = []
for company in companyList:
    data = company.split(',')
    data[-1] = eval(data[-1])
    data[5] = eval(data[5])
    dividendYield = (data[-1]/data[5]) * 100
    dividendYield = round(dividendYield,2)
    data.append(dividendYield)
    growthPercent.append(data)
growthPercent.sort(key=lambda company:company[-1],reverse=True)
print(f"{'Company':<20}{'Symbol':<10}{'Yield as of 12/31/2013':<20}")
for i in range(10):
    company = growthPercent[i][0]
    symbol = growthPercent[i][1]
    yield_value = growthPercent[i][-1]
    print(f"{company:<20}{symbol:<10}{yield_value:<20}")

    
