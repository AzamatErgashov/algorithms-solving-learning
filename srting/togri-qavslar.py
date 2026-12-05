s = ")((("
pairs = {')':'('}
son = 0


for i in s:
    if i == '(':
        son += 1
    elif i == ')':
        son -= 1

    if son < 0:
        print(False)
        break
else:
    print(son == 0)