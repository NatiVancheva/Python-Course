numbers = list(map(int, input().split()))
total_removed = 0

while numbers:
    index = int(input())

    if index < 0:
        removed = numbers[0]
        numbers[0] = numbers[-1]
    elif index >= len(numbers):
        removed = numbers[-1]
        numbers[-1] = numbers[0]
    else:
        removed = numbers.pop(index)

    total_removed += removed

    for i in range(len(numbers)):
        if numbers[i] <= removed:
            numbers[i] += removed
        else:
            numbers[i] -= removed

print(total_removed)
