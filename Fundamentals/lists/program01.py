#Finding largest value in the list
list = [2,89,23,56,12,34,67,34,12,2,23]
largest = None
for i in list:
    if largest is None:
        largest = i
    elif largest < i:
        largest = i
print(largest)