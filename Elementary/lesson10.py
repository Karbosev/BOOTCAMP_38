"""
2-цикл -> for
    range() -> диапазон
"""
from curses.ascii import isalpha

for i in range(1, 10):
    print(f'2 x {i} = {2*i}\t'
        f'3 x {i} = {3*i}\t'
        f'4 x {i} = {4*i}\t'
        f'5 x {i} = {5*i}\t')
print()
for i in range(1, 10): 
    print(f'6 x {i} = {6*i}\t'
        f'7 x {i} = {7*i}\t'
        f'8 x {i} = {8*i}\t'
        f'9 x {i} = {9 * i}\t')
n = int(input("Введите число для таблицы умножения: "))
print(f"\nТаблица умножения на {n}:")
for i in range(1, 10):
    print(f"{n} x {i} = {n * i}")

IK = ['брюки', 'очки', 'плавки', 'ноутбук', 'зарядник','загар крем', 'футболка', 'кроссы','брюки', 'очки',
'плавки', 'загар крем','футболка', 'кроссы', 'брюки']
взял = []
оставил = []
for o in IK:
    if o not in взял:
        взял.append(o)
    else:
        оставил.append(o)
print('Он взял с собой:', взял)
print('Он оставил дома:', оставил)
