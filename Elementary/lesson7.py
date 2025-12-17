#rus = int(input(90))
#info = int(input(90))
#match = int(input(90))
#total = rus + info + match
#if total <= 270:
    #print('Поздравляю')
#else:
    #print('Ошибка')

#practic = ['h#while True:
    #password = input('Введите пароль: ')
    #if len(password) < 8:
        #print('Короткий!')
        #continue
    #if '123' in password or 'abs' in password:
        #print('Нельзя повторять!')
        #continue
    #if password.isdigit():
        #print('Ошибка: Нет цифр!')
        #continue
    #if password.isalpha():
        #print('Ошибка: Нет букв!')
        #continue
    #if password.isalnum():
        #print('Ошибка: Нет символов!')
    #else:
        #print('Поздравляю: Надежный пароль\nХорошого дня "_"')
        #breakello', 'sos',['hi',[1,2,3,4,5,['sos',['finish']]]]]
#print(practic[2][1][5][1][0][5])
while True:
    password = input('Введите пароль: ')
    if len(password) < 8:
        print('Короткий!')
        continue
    if "123" in password or "abs" in password:
        print('Нельзя повторять!')
        continue
    if not password.isdigit():
        print('Ошибка: нет цифр!')
        continue
    if password.isalpha():
        print('Ошибка: нет цифр')
        continue
    if password.isalnum():
        print('Ошибка: нет символов!')
    else:
        print('Надёжный пароль')
        break




