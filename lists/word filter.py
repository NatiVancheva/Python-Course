words = input().split()
needed_words = [word for word in words if len(word) % 2 == 0]
print("\n".join(needed_words))