# number_of_rooms = int(input())
# total_free_chairs = 0
# for room in range(1, number_of_rooms + 1):
#     information = input().split()
#     chairs = information[0]
#     visitors = information[1]
#     needed_chairs_in_room = len(chairs) - int(visitors)
#     if needed_chairs_in_room < 0:
#         print(f"{abs(needed_chairs_in_room)} more chairs needed in room {number_of_rooms}")
#     else:
#         total_free_chairs += needed_chairs_in_room
# if total_free_chairs >= 0:
#     print(f"Game On, {total_free_chairs} free chairs left.")

number_of_rooms = int(input())
total_free_chairs = 0
enough_chairs = True

for room in range(1, number_of_rooms + 1):
    chairs, visitors = input().split()
    free_chairs = len(chairs) - int(visitors)

    if free_chairs < 0:
        print(f"{abs(free_chairs)} more chairs needed in room {room}")
        enough_chairs = False
    else:
        total_free_chairs += free_chairs

if enough_chairs:
    print(f"Game On, {total_free_chairs} free chairs left")