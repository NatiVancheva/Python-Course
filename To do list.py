notes = [0] * 10
while True:
    command = input()
    if command == "End":
        break
    symbols = command.split("-")
    priority = int(symbols[0]) - 1
    note = symbols[1]
    notes.pop(priority)
    notes.insert(priority, note)
    result = [element for element in notes if element != 0]
    print(result)