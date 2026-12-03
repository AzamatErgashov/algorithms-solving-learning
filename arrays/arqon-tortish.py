n = [1, 2, 3, 4]

# natija = [1, 1, 1, -1]
left = 0
right = sum(n)
result = []

for item in n:
    right -= item

    if right - left > 0:
        result.append(1)
    elif right - left < 0:
        result.append(-1)
    else:
        result.append(0)

    left += item



