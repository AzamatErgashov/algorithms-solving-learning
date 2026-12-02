def generate_row(previous):
    next_ = [1]
    for i in range(len(previous)):
        next_.append(previous[i] + previous[i-1])

    next_.append(1)
    return next_
def generate(n):
    result = []
    row = [1]

    for i in range(n-1):
        row = generate_row(row)
        result.append(row)

    return result

