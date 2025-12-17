
students = {
    'last_name': 'KARBOZOV',
    'first_name': 'ANARBEK'
}
print(students)

#1
clas = [20, 15, 18, 22, 10]
student = 18
i = 0
while i < len(clas):
    t = clas[i]
    if t > student:
        print('класс', i + 1,'исключили', t - student, 'учеников')
    elif t < student:
        print('класс', i + 1,'осталось', t - student, 'места')
    else:
        print('класс', i + 1,'ровно', student, 'учеников')
    i += 1
#2
for byk in range(101):
    for corov in range(101):
        tel = 100 - byk - corov
        if tel >= 0 and (10000 * byk + 5000 * corov + 500 * tel == 100000):
            print(byk, corov, tel)

#3
# x = int(input('x ='))
# y = int(input('y ='))
# day = 1
# while x < y:
#     x *= 1.1
#     day += 1
# print(day)

#4
# while True:
#     p = input('пароль:')
#     if len(p) < 8:
#         print('короткий!')
#         continue
#     if '123' in p or 'abs' in p:
#         print('нелзя повторять!')
#         continue
#     d = l = s = 0
#     for ch in p:
#         if ch.isdigit():
#             d = 1
#         elif ch.isalpha():
#             l = 1
#         else:
#             s = 1
#     r = {
#         0:'без цифр ошибка',
#         1:'без букв ошибка',
#         2:'без символов ошибка'}
#     if not d:
#         print(r[0])
#         continue
#     if not l:
#         print(r[1])
#         continue
#     if not s:
#         print(r[2])
#         continue
#     print('надежный пароль')
#     break

#5
a = int(input('введите цифру:'))
b = int(input('введите цифру:'))
o = input('введите символы: ')
if o == '+':
    print(a + b)
elif o == '-':
    print(a - b)
elif o == '*':
    print(a * b)
elif o == '/':
    print(a / b)

#6
# #int | калдыксыз баарлык сан
# float | калдыкту сандар
# str | барлык создор сандар
# bool | true-false
# list | списки (массив)
# tuple | кортеж()
# dict | словар key -valye
# set | множество

#7
t = 5
s = []
while True:
    n = int(input('введите число:'))
    s.append(n)
    if n == t:
        break
print('попыток:', len(s))
print('спс попыток:', s)

#8


#9
# s- показывает все содержимое
# Is -а = показывает скыртые папки
# cd ".." ." = заходит в "..." папку
# cd = выход до НОМЕ
# cd .. = выход из папки
# mkdir =создает папку
# rm -rf = удаляет папку
# touch = создает файл
# pwd = показывает место где вы стоите
# clear =очистит терминал
# cp
# cat
# echo
# nano
# mv

#10
# while — пока условие истинно
# for — проходит по элементам