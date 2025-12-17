

#while True:
    #print('baya - tosh')
    #a = int(input()) #any
    #print(a)

#a = 0
#while a <= 20:
    #print('ANARCHIK', a)
    #a += 1
#ben = input('')
#while True:
    #ben = input()
    #if ben >= 'q':
        #print('Запрещено использовать алфавит <q>')

while True:
    password = input('Введите пароль: ')
    if len(password) < 8:
        print('Короткий!')
        continue
    if '123' in password or 'abs' in password:
        print('Нельзя повторять!')
        continue
    if password.isdigit():
        print('Ошибка: Нет цифр!')
        continue
    if password.isalpha():
        print('Ошибка: Нет букв!')
        continue
    if password.isalnum():
        print('Ошибка: Нет символ/home/anarbek/Рабочий стол/BOOTCAMP_38/Comprehenshinов!')
    else:
        print('Поздравляю: Надежный пароль\nХорошого дня "_"')
        break


# while True:
#     password = input('Введите пароль:')
#     if len(password) < 8:
#         print('Короткий!')  #strip: это удаляет последователь
#         continue
#     if '123' in password or 'abs' in password:
#         print('Нельзя повторять!')
#         #print('Поздравляю: Надежный пароль\nХорошого дня "_"')
#         continue
#     if password.isalpha() == password:
#         print('Нет цифр!')
#         continue
#     if password.isdigit() == password:
#         print('Нет букв!')
#         continue
#     if password.isalnum() == password:
#         print('Нет символов!')
#         continue
#     else:
#         print('Поздравляю: Надежный пароль\nХорошого дня "_"')
#     break









