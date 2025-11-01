n = int(input())
positives = []
negatives = []
count_positives = 0
sum_of_negatives = 0
for number in range(n):
    new_number = int(input())
    if new_number > 0:
        positives.append(new_number)
        count_positives += 1
    else:
        negatives.append(new_number)
        sum_of_negatives += new_number
print(positives)
print(negatives)
print(f"Count of positives: {count_positives}")
print(f"Sum of negatives: {sum_of_negatives}")


