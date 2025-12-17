import csv
with open('students.csv', 'w', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Name', 'Age', 'City'])
    w.writerow(['Alihan', 17, 'Osh'])
    w.writerow(['Imron', 15, 'Batken'])
    w.writerow(['Ilimbek', 17, 'Osh'])

students = [
    ['Name', 'Age'],
    ['Alihan', 17],
    ['Imran', 15],
    ['Sayan', 16],
    ['Nazar', 26],
    ['beka',38],
    ['Galdir',16]
]
with open('students.csv', 'w', encoding='utf-8') as file:
    w = csv.writer(file)
    w.writerows(students)

# female = [
#
# ]
#
# male =[
#
# ]
# with open('students.csv', 'r', newline='', encoding='utf-8') as file:
#     r = csv.reader(file)
#     next(r)
#     for i in r:
#         if i[2] == 'Female':
#             female.append(i)
#         elif i[2] == 'Male':
#             male.append(i)
# print(female)
# print(male)
# with open('female.csv', 'w', newline='', encoding='utf-8') as f:
#     w = csv.writer(f)
#     w.writerows(female)
#
# with open('male.csv', 'w', newline='', encoding='utf-8') as f:
#     w = csv.writer(f)
#     w.writerows(male)



