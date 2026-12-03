from unittest import result

n = [1,2,3,4]

# Natija: [24,12,8,6]
left = 0
right = len(n) - 1

sonlar = 1
total = 1
total2 = 1
prefix = []
suffix = []

result = []
for i in range(len(n)-1):
    n.pop(left)
    for item in n:
        sonlar *= item
        result.append(total)
        print('s',item)
    left += 1
    # total *= i
    # prefix.append(total)
    # total2 *= n[right]
    # suffix.append(total2)
    # # print(right)
    # right -= 1


print(total)
# print(prefix)
# print(suffix)