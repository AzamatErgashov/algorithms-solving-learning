n = [1,2,3,4]

# Natija: [24,12,8,6]
left = 0
right = len(n) - 1

total = 1
total2 = 1
prefix = []
suffix = []
result = []

for i in n :
    print(i)
    total *= i
    prefix.append(total)
    total2 *= n[right]
    suffix.append(total2)
    right -= 1

suffix.reverse()

for i in range(len(n)):
    left, right = 1, 1
    if i > 0:
        left = prefix[i-1]
    if i < len(n) - 1:
        right = suffix[i+1]
    prod = left * right
    result.append(prod)

print('prefix' , prefix)
print('suffix', suffix)
result.reverse()
print(result)