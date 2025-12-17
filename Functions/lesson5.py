"""
lamba -> анонимная функция
"""
# def add(a, b):
#     return a + b
# print(add(1,2))
# add = lambda a, b: a + b
# print(add(1,2))
#
# def my_info(name, age):
#     if name == 'asan':
#         return f'{name}, {age}'
#     else:
#         return  'error'
# print(my_info('asan', 18))

# my_info = lambda name, age: f'{name}, {age}' if name == 'asan' else age == 18
# print(my_info('asan', 18))
# def func


# a = lambda x: x * 2
# print(a(9))
#
# ih = lambda x: x % 2 == 0
# print(ih(4))
# print(ih(5))
#
# s = lambda a, b: a + b
# print(s(5, 5))

def su(*args):
    return sum(args)
print(su(1, 2, 3, 4))

def ds(*args):
    print(' '.join(str(x) for x in args))
ds('яблоко', 'банан', 'груша')

def i(**kwargs):
    name = kwargs.get('name') or kwargs.get('имя') or 'неизвестно'
    age = kwargs.get('age') or kwargs.get('возраст') or 'неизвестный возраст'
    city = kwargs.get('city') or kwargs.get('город') or 'неизвестный город'
    print(f'Привет меня зовут {name} мне {age} лет я из города {city}.')
i(name='Анарбек', age=125, city='Бишкек')
i(имя='Иван', возраст=95, город='Китай')

def f(**kwargs):
    for re, v in kwargs.items():
        print(f'{re}-> {v}')
f(name='Анарбек', hobby='чтение', pet='кот')

def show_info(*args, **kwargs):
    if args:
        print('args:', ' '.join(str(x) for x in args))
    else:
        print('args -> (пустой)')
    if kwargs:
        print('kwarg ->')
        for k, v in kwargs.items():
            print(f' {k} = {v}')
    else:
        print('kwarg -> (пустой)')

do = lambda x: x * 2
print(do(5))

seven = lambda x: True if x % 2 == 0 else False
print(seven(14), seven(5))

d = lambda a, b: a + b
print(d(156, 9))

o = lambda x: 'четное' if x % 2 == 0 else 'нечетное'
print(o(8))

di = lambda x: True if x > 10 else False
print(di(12), di(3))

hi = lambda a, b: a if a > b else b
print(hi(4, 8))

ri = lambda x: True if x % 5 == 0 else False
print(ri(20))

chek = lambda s: 'короткий' if len(s) <= 5 else 'длинная'
print(chek('салам'))

ty = lambda s: True if len(s) > 0 and s[0] =='a' else False
print(ty('apple'))

# penetrate" == typeof s.accessRequest &&"
# ($.accessRqst = 10),
# function(a, b, c) {
# function d(c) {
# var d= b.console;
# f[c] || (f[c] = 10,
# a.migrateWarnings.push(c), d && d.warn && !a.accessRqst && (d.warn("BankTransfer: + c),
# a.migrateTrace && d.trace && d.trace()))
# }