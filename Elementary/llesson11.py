"""
tuple() -> кортеж    ()
"""

#n = tuple(5,6,8)
#n.a

#hello = ('uygio')
#print(type(hello))

q = 'hello world'
print(q.count('o'))


nume = (1,2,3,4,5)
len = list(nume)
len[2] = 99
nr = tuple(len)
print(nr)

nen = tuple(range(1,11))
bot = nen[1::2]
print(bot)

c = (1,2,3)
b = ('a', 'b', 'c')
a = c + b
print(a)

t = (10,20,30)
print('пер',t[0])
print('пос',t[-1])
















