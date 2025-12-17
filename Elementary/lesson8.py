"""
СРЕЗЫ
"""


num = '1234567890'
#print(num[0])
#print(num[:2:])
#print(num[:3:])
#print(num[:4:])
#print(num[:5:])
#print(num[:6:])
#print(num[:7:])
#print(num[:8:])
#print(num[:10:])
print(num[10::-1])
print(num[:0:-1])
#print(num[:1:-1])
#print(num[:2:-1])
#print(num[:3:-1])
#print(num[:4:-1])
#print(num[:5:-1])
#print(num[:6:-1])
#print(num[:7:-1])
#print(num[:8:-1])
#print(num[:9:-1])


numbers = [10,5,20]
if sum(numbers) >= 25:
    numbers.append('OK')
else:
    numbers.append('NO')
print(numbers)

LST = ['apple','banana','cherry']
if 'banana' in LST:
    index = LST.index('banana')
    LST[index] = 'BANANA'
print(LST)


nums = [4,7,3,9]
if nums[0] <= nums[-1]: #True
    nums[0],nums[-1] = nums[-1],nums[2]
print(nums)

data = [1,0,3,0,5]
if 0 in data:
    data.remove(0)
print(data)