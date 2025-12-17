import json
# from xml.etree.ElementTree import indent


def load_data():
    try:
        with open('books.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        data = [
            {'title': 'Жамийла', 'author': 'Чынгыз Айтматов', 'year': 1958},
            {'title': 'Биринчи мугалим', 'author': 'Чынгыз Айтматов', 'year': 1962},
            {'title': 'Саманчынын жолу', 'author': 'Чынгыз Айтматов', 'year': 1963},
            {'title': 'Кыямат', 'author': 'Чыңгыз Айтматов', 'year': 1986}
        ]
        with open('books.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        return data

def save_data(data):
    with open('books.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_book():
    print('\nДобавление книги')
    title = input('Название: ')
    author = input('Автор: ')
    year = input('Год: ')
    if not year.isdigit():
        print('Ошибка: год должен быть числом\n')
        return
    data = load_data()
    data.append({'title': title, 'author': author, 'year': int(year)})
    save_data(data)
    print('Книга добавлена\n')

def remove_book():
    print('\nУдаление книги')
    name = input('Введите название: ')
    data = load_data()
    new_data = []
    for b in data:
        if b['title'].lower() != name.lower():
            new_data.append(b)
    if len(new_data) == len(data):
        print('Книга не найдена\n')
    else:
        save_data(new_data)
        print('Книга удалена\n')

def search_book():
    print('\nПоиск книги')
    q = input('Введите название или автора: ').lower()
    data = load_data()
    found = []
    for b in data:
        if q in b['title'].lower() or q in b['author'].lower():
            found.append(b)
    if not found:
        print('Ничего не найдено\n')
    else:
        print('Найденные книги:')
        for b in found:
            print(b['title'], '|', b['author'], '|', b['year'])
        print()

def show_all():
    print('\nВсе книги:')
    data = load_data()
    if not data:
        print('Каталог пуст\n')
        return
    for b in data:
        print(b['title'], '|', b['author'], '|', b['year'])
    print()

def menu():
    load_data()
    while True:
        print('___ВЫБЕРИТЕ ЦИФР___')
        print('1 — Добавить книгу')
        print('2 — Удалить книгу')
        print('3 — Поиск книги')
        print('4 — Показать все книги')
        print('0 — Выход')
        choice = input('Выберите действие: ')
        if choice == '1':
            add_book()
        elif choice == '2':
            remove_book()
        elif choice == '3':
            search_book()
        elif choice == '4':
            show_all()
        elif choice == '0':
            print('До свидания')
            break
        else:
            print('Ошибка ввода\n')
menu()

# else:
# return 'Недостаточно средств.'
# if self.balance >= self.price: