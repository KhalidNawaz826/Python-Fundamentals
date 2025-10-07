def countOddNumbr(low,high):
    odd = []
    for i in range(low,high+1):
        if i%2==0:
            pass
        else:
            odd.append(i)
    return odd

low = int(input("Enter low number: "))
high = int(input("Enter high number: "))
print(countOddNumbr(low,high))