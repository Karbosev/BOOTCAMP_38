"""
try > код который может вызвать ошибку
except > исключение ошибка (
else > если ошибка нет выполняется else
finally > код который выполняется всегда
"""

# try:
#     a = 12
#     b = 0
#     c = a / b
#     print(f'Результат деления: {c}')
# except ZeroDivisionError:
#     print(f'Нельзя делить на ноль!')
# while True:
#     try:
#         a = (input(' Введите цифр'))
#         gu = int(a)
#         res = 20 / gu
#         print(f'Успешно {gu} : {res}')
#     except ValueError:
#         print('Ошибка введите цифр: ')
#     except ZeroDivisionError:
#         print('Ошибка деления на ноль!')
#

# my_list = [2, 5, 10]
# try:
#     item = my_list[2]
#     print(f'Елемент:', item)
# except IndexError:
#     print(f'Ошибка')

# d = {'name': 'Anarbek', 'age': 16}
# try:
#     print(d['city'])
# except KeyError:
#     print('Неправилный клучь')
#1
# try:
#     fr = '4' + 3
#     num = [1, 2, 3]
#     print(num[10])
#     print(x)
# except TypeError:
#     print('Alihan')
# except IndexError:
#     print('Krasavchik')
# except NameError:
#     print('Altyn Bashyn Aman Bolsun')
s = input('Введите сумму: ').strip()
try:
    if s == '':
        print(5000)
    else:
        print(int(s) * 5)
except TypeError:
    print('TypeError произошёл')
except IndexError:
    print('IndexError произошёл')
except NameError:
    print('NameError произошёл')