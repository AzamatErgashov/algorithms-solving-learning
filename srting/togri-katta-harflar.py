def isupper(my_string):
    start, end = 65, 90
    for ch in my_string:
        if not start <= ord(ch) <= end:
            return False
        return True


def islower(my_string):
    start, end = 97, 122
    for ch in my_string:
        if not start <= ord(ch) <= end:
            return False
        return True

def capital(word):
    if isupper(word) or islower(word):
        return True
    return isupper(word[:1]) and islower(word[1:])

print(capital('saalom'))