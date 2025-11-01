n = int(input())
word = input()
words = []

for strings in range(n):
    string = input()
    words.append(string)
print(words)
for i in range(len(words) - 1, -1, -1):
    element = words[i]
    if word not in element:
        words.remove(element)
print(words)
