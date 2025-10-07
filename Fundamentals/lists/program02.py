#Finding smallest value in list
list = [23,89,18,56,12,34,67,34,2,12,18,23]
smallest = list[0]
for i in list:
    if smallest > i:
        smallest = i
print(smallest)