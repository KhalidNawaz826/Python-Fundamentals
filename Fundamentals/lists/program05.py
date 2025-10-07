#Create a program to find the second largest element in a list.
numbers = [2,89,23,56,12,34,67,34,12,2,23]
largest = None
sec_largest = None

for num in numbers:
    if largest is None or largest < num:
        sec_largest = largest
        largest = num
    elif sec_largest < num and sec_largest != largest:
        sec_largest = num

print("The second largest number is ",sec_largest)
