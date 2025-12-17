"""""
Класстар жана обьектилер
"""
from markdown_it.common.html_re import processing

'CamelCase'

class AlihandynGulu:
    def __init__(self, name, price, total):
        self.name = name
        self.price = price
        self.total = total

    def gul_info(self):
        return self.name, self.price, self.total

# gul = AlihandynGulu('Roza', 5000, 20)
# print(gul.gul_info())
#
#
# class My_info:
#     def __init__(self, Username, Name, Age):
#         self.Username = Username
#         self.Name = Name
#         self.Age = Age
#     def my_User(self):
#         return self.Username
#     def my_name(self):
#         return self.Name
#     def my_age(self):
#         return self.Age
#
# name = My_info('Anar', 'Kar',16 )
# print(name.my_User())
# print(name.my_name())
# print(name.my_age())


# class  Person:
#     def __init__(self, balance, price):
#         self.balance = balance
#         self.price = price
#
#     def info(self):
#             ch = self.balance - self.price
#             return (f'Ваш баланс: {self.balance} сом \n'
#                 f'Цена товара: {self.price}сом \n'
#                 f'У вас осталось {ch} сом')
# a = Person(500, 450)
# print(a.info())


import random
class SentMesenger:
    ini = ['self', 'salam', 'hi', 'privet', 'good']
    def info(self):
        print(random.choice(self.ini))

jjkh = SentMesenger()
jjkh.info()
