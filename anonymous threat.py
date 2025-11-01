def merge(some_list, current_command):
    start_index, end_index = int(current_command[1]), int(current_command[2])
    if start_index not in len(some_list): # start_index is not valid
        start_index = 0
    if end_index not in len(some_list):
        end_index = len(some_list) - 1
    some_list[start_index] = "".join(some_list[start_index: end_index + 1])
    some_list = some_list[:start_index + 1] + some_list[end_index + 1:]
    return some_list

def divide(some_list, current_command):
    index, partitions = int(current_command[1]), int(current_command[2])
    element = some_list[index]
    partition_size = len(element) // partitions
    partitioned_elements = []
    number_of_partition = 0
    for current_index in range(0, len(element), partition_size):
        number_of_partition += 1
        if number_of_partition == partitions:
            current_partition = element[current_index:]
            partitioned_elements.append(current_partition)
            break
        else:
            current_partition = element[current_index:current_index + partition_size]
            partitioned_elements.append(current_partition)
    some_list = some_list[:index] + partitioned_elements + some_list[index + 1:]
    return some_list

initial_string_as_list = input().split()
command = input()
while command != "3:1":
  command = command.split()
  action = command[0]
  if action == "merge":
      initial_string_as_list = merge(initial_string_as_list, command)
  elif action == "divide":
      initial_string_as_list = divide(initial_string_as_list, command)
  command = input()
print(" ".join(initial_string_as_list))



# data = input().split()
#
# while True:
#     command = input()
#     if command == "3:1":
#         break
#
#     parts = command.split()
#     action = parts[0]
#
#     if action == "merge":
#         start_index = int(parts[1])
#         end_index = int(parts[2])
#
#         # Clamp indexes
#         start_index = max(0, start_index)
#         end_index = min(len(data) - 1, end_index)
#
#         # Merge only if indexes are valid
#         if start_index < end_index:
#             merged = ''.join(data[start_index:end_index + 1])
#             # Replace the merged range with one element
#             data = data[:start_index] + [merged] + data[end_index + 1:]
#
#     elif action == "divide":
#         index = int(parts[1])
#         partitions = int(parts[2])
#         element = data[index]
#         part_size = len(element) // partitions
#         divided = []
#
#         start = 0
#         for i in range(partitions):
#             # Make last part take the remainder (if not divisible)
#             if i == partitions - 1:
#                 divided.append(element[start:])
#             else:
#                 divided.append(element[start:start + part_size])
#                 start += part_size
#
#         # Replace the original element with the divided parts
#         data = data[:index] + divided + data[index + 1:]
#
# print(' '.join(data))
