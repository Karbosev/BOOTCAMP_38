from mymath import add, city, mul, de, Error
from utils import email, password, phone
from validator import i , tt, k
#1
print(add(5, 3))
print(city(10, 4))
print(mul(2, 6))
#2
try:
    print(de(10, 0))
except Error as e:
    print(e)
#3
print(email('anarbekkr234@gmail.com'))
print(password('banan112b1a2n3'))
print(phone('+996700234234'))
print(i([1, 2, 2, 3, 1, 4]))
print(tt([1, [2, 3], [4, [5, 6]]]))
print(k([1, 2, 3, 4, 5, 6, 7], 3))