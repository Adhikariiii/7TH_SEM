from functools import reduce
number = [ 1, 2,3,4,5,6,7,8,9 ]

def result(a):
    return a*2

answer = map(result, number)
# print(list(answer))



even = filter(lambda n : n % 2 == 0, number)
# print(list(even))

expenses = [
    ('prabit', 22),
    ('loshan', 23)
]
sum = reduce(lambda a,b: a[1] + b[1], expenses)
print(sum)