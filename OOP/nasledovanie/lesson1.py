"""
OOP -
"""

# class Zhivotnoe:
#     def dyshat(self):
#         return 'Животное дышит'
#
# class Sobaka(Zhivotnoe):
#     def Sobaka(self):
#         return 'Собака лает'
#
# class Koshka(Zhivotnoe):
#     def meow(self):
#         return 'Кошка мяукает'
#
# s = Sobaka()
# k = Koshka()
# print(s.dyshat())
# print(k.meow())
# print(s.Sobaka())

# class Frukt:
#     def sest(self):
#         print('Фрукт съеден')
# class Yabloko(Frukt):
#     def est(self):
#         print('Яблоко съедено')
# a = Yabloko()
# a.est()


class Avtomobil:
    def __init__(self, marka, versia, mosh, nioton, obem, razgon, god, do):
        self.marka = marka
        self.versia = versia
        self.mosh = mosh
        self.nioton = nioton
        self.obem = obem
        self.razgon = razgon
        self.god = god
        self.do = do

    def info(self):
        return (
            f'Марка: {self.marka}\n'
            f'Версия: {self.versia}\n'
            f'Мощность: {self.mosh}\n'
            f'Крутяший момент: {self.nioton}\n'
            f'Обеъм мотора: {self.obem}\n'
            f'Разгон до 100км/ч примерно за: {self.razgon} секунды\n'
            f'Год выпуска: от {self.god} '
            f'до {self.do}'
        )

class SportivnyAvtomobil(Avtomobil):
    def __init__(self, marka, versia, mosh, nioton, obem, razgon, god, do, skorost):
        super().__init__(marka, versia, mosh, nioton, obem, razgon, god, do)
        self.skorost = skorost

    def info(self):
        baza = super().info()
        return baza + f'\nМаксимальная скорость: {self.skorost}KM|Ч (органичение электроникой)'
car = SportivnyAvtomobil('Mercedes-Benz', 'W210 E55 Kompressor', '500HP', '700HM', 5.4, 4.8, 1999, 2002, 280)
print(car.info())
#
#
#
# class Computer:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#     def info(self):
#         return f'{self.brand} {self.model}'
#
# class CPU(Computer):
#     def __init__(self, brand, model, cores):
#         super().__init__(brand, model)
#         self.cores = cores
#     def info(self):
#         return f'{self.brand} {self.model} - CPU: {self.cores} cores'
#
# class GPU(Computer):
#     def __init__(self, brand, model, vram):
#         super().__init__(brand, model)
#         self.vram = vram
#     def info(self):
#         return f'{self.brand} {self.model} - GPU: {self.vram} GB VRAM '
#
# u = CPU('Dell', 'XPS', 14)
# print(u.info())
#
#
# class Computer:
#     def __init__(self, brand, model, powered_on=False):
#         self.brand = brand
#         self.model = model
#         self.powered = powered_on
#
#     def power_on(self):
#         if self.powered:
#             return f'{self.brand} {self.model} is already on.'
#         self.powered = True
#         return f'{self.brand} {self.model} powered on.'
#
#     def power_off(self):
#         if not self.powered:
#             return f'{self.brand} {self.model} is already off.'
#         self.powered = False
#         return f'{self.brand} {self.model} powered off.'
#
#     def display_status(self):
#         status = 'on' if self.powered else 'off'
#         return f'{self.brand} {self.model} is {status}.'
#
# class Laptop(Computer):
#     def __init__(self, brand, model, battery_life, powered=False):
#         super().__init__(brand, model, powered)
#         self.battery_life = battery_life
#
#     def power_on(self):
#         if self.battery_life <= 0:
#             return f'{self.brand} {self.model} cannot power on: battery empty.'
#         return super().power_on()
#
#     def display_status(self):
#         base = super().display_status()
#         return f'{base} Battery life: {self.battery_life} h.'
#
# cpu = Laptop('Dell', 'XSP', 15)
# print(Laptop.power_on(cpu))
# print(Laptop.display_status(cpu))
#
#
