#vasia = int(input())
#if vasia % 2 == 0:
    #print('YES')
#elif vasia != 2:
    #print('NO')
from pyparsing import White

while True:
    ji = int(input('Укажите число \nот 0 до 27 \nот 57 до 100'))
    if ji >= 0 and ji <= 27:
        print('Успешно')
        continue
    if ji >= 57 and ji <= 100:
        print('Успешно')
        continue
    else:
        print('Ошибка \n Повторите попыток')


#a = 10
#b = 5
#if a > b:
    #print(a + 2)
#elif b > a:
    #print(b + 2)

