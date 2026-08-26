#my_list.sort(reverse = True) - sortirane
#.pop() - изтрива последния елемент от листа, може да добавя нов елемент към листа, скобите стои индекса
#number = my_list.pop()
#print(number)

# insert(index, element) - dobawqne po inteks na stoinost

#.index() - tyrsene na indeks
#count() - broi
#reverse - obrushta lista
# del list[index] iztriwa
 # for index in range(len(my_list)):
 #  if my_list[index] == "a":
        #del my_list[index]
        #print(f"Index: {index}", end= ", ")
        #print(my_list)
# split() razdelq po stringowe s interwal

numbers = input().split()
opposite_numbers = []
for element in numbers:
    opposite_number = -int(element)
    opposite_numbers.append(opposite_number)
print(opposite_numbers)
