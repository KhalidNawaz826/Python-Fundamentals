smallest = None
for num in [23, 15, 67,5, 98, 29]:
    if smallest is None:
        smallest = num
    elif num < smallest:
        smallest = num
    print(smallest, num)
print("Smallest number: ", smallest)
    