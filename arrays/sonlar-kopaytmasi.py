n = [1,2,3,4]

# Natija: [24,12,8,6]
left = 0
right = len(n) - 1

total = 1
total2 = 1
prefix = []
suffix = []

for i in n:
    n.pop(left)
    for item in n:
        total *= n

    left += 1
    # total *= i
    # prefix.append(total)
    # total2 *= n[right]
    # suffix.append(total2)
    # # print(right)
    # right -= 1



# print(prefix)
# print(suffix)