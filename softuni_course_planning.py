initial_schedule = input().split(", ")
while True:
    command = input()
    if command == "course start":
        break

    parts = command.split(":")
    action = parts[0]
    lesson = parts[1]

    if action == "Add":
        initial_schedule.append(lesson)

    elif action == "Insert":
        index = int(parts[2])
        if lesson not in initial_schedule:
            initial_schedule.insert(index, lesson)

    elif action == "Remove":
        if lesson in initial_schedule:
            initial_schedule.remove(lesson)
        exercise = f"{lesson}-Exercise"
        if exercise in initial_schedule:
            initial_schedule.remove(exercise)

    elif action == "Swap":
        lesson2 = parts[2]
        idx1, idx2 = initial_schedule.index(lesson), initial_schedule.index(lesson2)
        initial_schedule[idx1], initial_schedule[idx2] = initial_schedule[idx2], initial_schedule[idx1]

        ex1, ex2 = f"{lesson}-Exercise", f"{lesson2}-Exercise"
        if ex1 in initial_schedule:
            initial_schedule.remove(ex1)
            initial_schedule.insert(initial_schedule.index(lesson) + 1, ex1)

        if ex2 in initial_schedule:
            initial_schedule.remove(ex2)
            initial_schedule.insert(initial_schedule.index(lesson2) + 1, ex2)

    elif action == "Exercise":
        exercise = f"{lesson}-Exercise"
        if lesson in initial_schedule:
            if exercise not in initial_schedule:
                initial_schedule.insert(initial_schedule.index(lesson) + 1, exercise)
        else:
            initial_schedule.append(lesson)
            initial_schedule.append(exercise)
for idx, title in enumerate(initial_schedule, 1):
    print(f"{idx}.{title}")



