n = [1,8,6,2,5,4,8,3,7]

left = 0
right = len(n) - 1
result = []
while left < right:
    if n[left] < n[right]:
        area = (right-left) * min(n[left],n[right])
        result.append(area)
        left+=1
    else:
        area = (right - left) * min(n[left], n[right])
        result.append(area)
        right -= 1



print(max(result))