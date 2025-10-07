#Reverse a list without using the reverse() method.
numbers = [2,89,23,56,12,34,67,34,12,2,23]
reversed_numbers = []
for i in range(len(numbers)-1,-1,-1):
    reversed_numbers.append(numbers[i])
print(reversed_numbers)