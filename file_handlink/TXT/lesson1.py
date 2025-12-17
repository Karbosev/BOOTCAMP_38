from os import write
# len()
# info = open('student.txt', 'w', encoding='utf-8')
# info.write('FAM: KV NAME: ANARBEK AGE: 17')
# info.close()
# text = open('student.txt', 'r', encoding='utf-8')
# text.seek(0)
# print(text.read(13))

# file = open('data,txt', 'w',encoding='utf-8')

with open('data,txt', 'r', encoding='utf-8') as file:
    print(file.read())

with open('data,txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()
    print('Количество строк:', len(lines))


with open('data,txt', 'r', encoding='utf-8') as file:
    for line in file:
        if 'python' in line.lower():
            print(line.strip())


name = input('Введите имя: ')
with open('users.txt', 'a', encoding='utf-8') as file:
    file.write(name + '\n')

with open('data,txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

with open('reversed.txt', 'w', encoding='utf-8') as file:
    for line in lines:
        file.write(line[::-1])