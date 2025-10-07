# add = lambda x,y : x + y
# print(add(5,4))

# square = lambda x: x**2
# print(square(5))


# even = lambda x: x % 2 == 0
# print(even(4))
# print(even(5))

# nums = list(range(5))
# print(nums)

# words = ["apple", "banana", "kiwi"]
# print(sorted(words, key=lambda i: len(i)))
# ['kiwi', 'apple', 'banana'] (sorted by length)


# def multiplier(n):
#     return lambda x: x * n
# multiply = multiplier(5)
# print(multiply(8))

students = [
    {"name": "Ali", "score": 85},
    {"name": "Sara", "score": 92},
    {"name": "Ahmed", "score": 78}
]

sort_list = sorted(students, key=lambda x:x["score"])
print(sort_list)