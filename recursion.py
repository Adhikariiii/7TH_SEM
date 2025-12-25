# def factorial(n):
#     if n==1: return 1
#     return n* factorial(n-1)

# print(factorial(1))


# Decorators
# def add_sprinkles(func):
#     def wrapper():
#      print('here is your sprinkels')
#     func()    
#     return wrapper

# @add_sprinkles
# def get_ice_cream():
#     print('here is your ice cream ')

# get_ice_cream()

# try:
#     result = 2/2 
# except ZeroDivisionError:
#     print('none of the numbers can be divided by zero so the answer is infinity or math error')
# finally:
#     print(result)
 
# try:
#  raise Exception('bruh what are you doing??')
# except Exception as error:
#  print(error)

# class DepressionNotFound(Exception):
#     print('this to shall pass')
#     pass
# try:
#     raise  DepressionNotFound()
# except DepressionNotFound:
#     print('You are doing great in the art of detachment')
# filename = 'test.txt'
# with open(filename, 'r') as file:
#     content = file.read()
#     print(content)

# numbers = [1,2,3,4,5,6]

# power_of_numbers = [ n**2 for n in numbers]
# print(power_of_numbers)

# class Dog:
#     def eat(self):
#         print('dog is eating dog food ')
#     def throwing(self):
#         print('dog is throwing some poop on the way ')

# class Cat:
#     def eat(self):
#         print('cat is eating cat food')
# animal1 = Dog()
# animal2 = Cat()

# animal1.eat()
# animal2.eat()
# animal1.throwing()

class Lotus:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __gt__(self, other):
        return True if self.age > other.age else False

abc  = ('kamal', 20)
bcd = ('puspa', 19)
print(abc > bcd)
        