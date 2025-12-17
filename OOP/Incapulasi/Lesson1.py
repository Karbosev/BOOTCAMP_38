"""
ИНКАПСУЛАЦИЯ
PRIVATE (__hello) приватный
PUBLIC (hello) публичный
PROTECTED (_hello) защищенный
"""
# import time
#
#sudo apt update
#sudo apt install -y curl python3.12 python3.12-venv python3.12-dev
# class Aikyz:
#     def __init__(self, model):
#         self.model = model
#
#     def calling(self):
#         for i in range(3):
#             time.sleep(3)
#             print('Идет звонок ...')
#
#     def Alihan(self, number):
#         print(f'Идет звонок на номер {number}...')
#         self.calling()
#         print('Ало Айкыз кайдасын жанке')
#         time.sleep(2)
#         print('Жакшы')
# h = Aikyz('Aplle 17 pro max')
# h.Alihan(+99677664590)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.aga = age
#
#     def info(self):
#         return f'{self.name} is {self.aga} years old'
#
# p = Person('Alihan', 18)
# print(p.info())
#
# class Private:
#     def __init__(self, email, password):
#         self.email = email
#         self.__password = password
#
#     def info(self):
#         return f'email: {self.email}, password: {self.__password}'
# p = Private(email='alihanloveaikyz@gmail.com', password='aikyzlove')
# print(p.info())

# class BankAccount:
#     def __init__(self):
#         self.__balance = 0
#
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#
#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#
#     def get_balance(self):
#         return self.__balance
# k = BankAccount()
# k.deposit(100)
# k.withdraw((int(input('Введите cумма: '))))
# print(k.get_balance())
#
# class User(BankAccount):
#     def __init__(self, email, account_number):
#         super().__init__()
#         self.__email = email
#         self.__account_number = account_number
#     def set_email(self, new_email):
#         if '@' in new_email:
#             self.__email = new_email
#             return self.__email
#         return 'Неверный email'
# r = User('', '647385')
# print(r.set_email('karbosev222@gmail.com'))


# class my_info:
#     def __init__(self, name, username, age, city):
#         self.name = name
#         self.username = username
#         self.age = age
#         self.city = city
#     def namen(self):
#         return self.name, self.username, self.age, self.city
# r = my_info('Азизбек', 'Садирдинов', 18, 'Манас')
# print(r.namen())
#
# a = 99
# b = 268743
# print(a * b)
#
# for i in range(1, 10):
#     print(f'2 x {i} = {2*i}\t'
#         f'3 x {i} = {3*i}\t'
#         f'4 x {i} = {4*i}\t'
#         f'5 x {i} = {5*i}\t')
# print()
# for i in range(1, 10):
#     print(f'6 x {i} = {6*i}\t'
#         f'7 x {i} = {7*i}\t'
#         f'8 x {i} = {8*i}\t'
#         f'9 x {i} = {9 * i}\t')
# n = int(input('Введите число для таблицы умножения: '))
# print(f'\nТаблица умножения на {n}:')
# for i in range(1, 10):
#     print(f'{n} x {i} = {n * i}')

class BankAccount:
    def __init__(self,owner: str):
        self.__owner = owner
        self.__balance = 0
    def deposit(self,amount: float) -> None:
        self.__balance += amount
    def withdraw(self,amount: float) -> bool:
        if amount < self.__balance:
            self.__balance -= amount
            return True
        return False
    def get_balance(self) -> int:
        return self.__balance
    def get_owner(self) -> str:
        return self.__owner
a = BankAccount('Alihan')
a.deposit(10000)
print(a.get_owner())
print(a.withdraw(6789))
print(a.get_balance())






