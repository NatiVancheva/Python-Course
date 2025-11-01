name_of_gifts = input().split()
final_gifts = []
while True:
    command = input()
    if command == "No Money":
        break
    parts = command.split()
    action = parts[0]
    if action == "OutOfStock":
        gift = parts[1]
        for i in range(len(name_of_gifts)):
            if name_of_gifts[i] == gift:
                name_of_gifts[i] = "None"
    elif action == "Required":
        gift = parts[1]
        index = int(parts[2])
        if index >= 0 and index < len(name_of_gifts):
            name_of_gifts[index] = gift
    elif action == "JustInCase":
        gift = parts[1]
        name_of_gifts[-1] = gift
for gift in name_of_gifts:
    if gift != "None":
        final_gifts.append(gift)
print(" ".join(final_gifts))

