#finding the largest value
largest = -1
for num in [8,89,23,76,20,15]:
    if num > largest:
        largest = num
    print(largest, num)
print("Largest number: ", largest)