messages = input().split()
deciphered_message = []
for message in messages:
    message = [character for character in message]  #list(message)
    numbers_as_string = ""
    index = 0
    for index in range(len(message)):
        if message[index].isdigit():
           numbers_as_string += message[index]
           index += 1
        else:
            break
    numbers_as_letter = chr(int(numbers_as_string))
    message = [numbers_as_letter] + message[index:]
    deciphered_message.append("".join(message))
    message[1], message[-1] = message[-1], message[1]
print(" ".join(deciphered_message))