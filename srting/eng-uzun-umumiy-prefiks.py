n = ["flower","flow","floght"]

my_list = []
my_text = ''

short = min(n, key=len)

for item in range(len(short)):
    if n[0][item] == n[1][item] and n[1][item] == n[2][item]:
        my_text += (n[0][item])

print(my_text)

#
def longestCommonPrefix(words: list) -> str:
    short = min(words, key=len)  # key len bu uzunligi buyicha eng kichigini ol degani
    n = len(short)
    prefix = ""
    for i in range(n):
        for word in words:
            if short[i] != word[i]:
                return prefix

        prefix = short[:i + 1]
    return short
