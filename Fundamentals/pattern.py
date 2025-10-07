population = 7000000000
year = 2011
flag = True
while flag:
    population+= (0.011 * population)
    year+=1
    if population >= 8000000000:
        print("Population in the ",year, " becomes ", population)
        flag = False