num = 234

sum = 0
product = 1
while num>0:
    r = num%10
    sum+=r
    product*=r
    num = num//10

print('sum: ', sum)
print('prod: ',product)