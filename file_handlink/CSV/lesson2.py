import csv
with open('students.csv',encoding='utf-8') as file:
    red = csv.DictReader(file)
    for ro in red:
        print(ro)




# with open('students.csv',encoding='utf-8') as file:
#     red = csv.DictReader
#     for red in students:
#         if int(students['Age']) > 25:
#             print(ro)

