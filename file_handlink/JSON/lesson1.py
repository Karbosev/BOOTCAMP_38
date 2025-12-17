import json

student = {
    'name': 'Anar', 'Age': 17,
    'name1': 'nazar', 'Age1': 18,
    'name2': 'Alihan', 'Age2': 17,
    'name3': 'Mars', 'Age3': 19,
    'name4': 'Ramazaaen', 'Age4': 17,
    'name5': 'Dolot', 'Age5': 17,
    'name6': 'Imron', 'Age6': 17,
    'name7': 'Baisogur', 'Age7': 17
}

with open('info.json', 'w',encoding='utf-8') as file:
    json.dump(student, file, ensure_ascii=False, indent=4)



# student_str = json.dumps(student, ensure_ascii=False, indent=4)
# print(student_str)
# print(type(student_str))
# with open('student.json', 'w', encoding='utf-8') as file:
#     json.dump(student, file, ensure_ascii=False, indent=4)
#
# with open('student.json', 'r', encoding='utf-8') as file:
#     student = json.dump(file)
#     print(student)

import json
student = {
    'name': 'Асан',
    'age': 22,
    'gender': 'male',
    'job': 'Engineer'
}
with open('info.json', 'w', encoding='utf-8') as file:
    json.dump(student, file, ensure_ascii=False, indent=4)

with open('info.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
for key, value in data.items():
    if key == 'name' and value == 'Асан':
        with open('chan.json', 'w', encoding='utf-8') as f:
            json.dump(value, f, ensure_ascii=False, indent=4)