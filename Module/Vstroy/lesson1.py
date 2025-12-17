"""
datetaim  Встроенный модуль -> пайчарм + питонду кочургондо ошолор мн чогу келуучу куралдар (функциялар)
"""
from datetime import timezone

# библиотека (пакеттер)
# from datetime import datetime
# # import datetime
# print(datetime.today())

# pm -> кечки
# am => эртеменки

# now_utc = timezone.utc
# print(now_utc)



from datetime import datetime
happy_birthday = datetime(year=2026, month=2, day=2, hour=0, minute=0, second=0, )
now = datetime.now()
if now < happy_birthday:
    den_roj = happy_birthday - now
    days = den_roj.days
    seconds = den_roj.seconds
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    sec = seconds % 60
    micro = den_roj.microseconds
    print(f'Калды: {days} кун -> {hours} саат -> {minutes} минута -> {sec} секунда -> {micro} микросекунда')
else:
    print('Отуп кетти')


data_den = {
    'Alihan': '11-29',
    'Beka': '02-21',
    'Ramazan': '03-13',
    'Nazar': '11-28'
}
today = datetime.now().strftime('%m-%d')
for name, den in data_den.items():
    if den == today:
        print(f'Сегодня день рождения: {name}, {den}')
        # print(f'Сегодня день рождения: {den}')
        break
else:
    print('Сегодня нет день рождения "_"')





















































