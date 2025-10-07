'''
Given an integer num, return the number of digits in num that divide num.

An integer val divides nums if nums % val == 0.
num=1248
'''

def divisers(num):
    temp = num
    count = 0
    while temp>0:
        r = temp%10
        if temp%r==0:
            count+=1
        temp = temp//10
    return count  

print(divisers(7))
