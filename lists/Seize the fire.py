fire_level = input()
water_quantity = int(input())
fire_cells = fire_level.split("#")
effort = 0
total_fire = 0
put_out_cells = []
fire_ranges = {
    "High": (81, 125),
    "Medium": (51, 80),
    "Low": (1,50)
}
for cell in fire_cells:
    type_fire, fire_value = cell.split(" = ")
    value = int(fire_value)

    if fire_ranges[type_fire][0] <= value <= fire_ranges[type_fire][1] and water_quantity >= value:
        water_quantity -= value
        effort += value * 0.25
        total_fire += value
        put_out_cells.append(value)
print("Cells:")
for val in put_out_cells:
    print(f" - {val}")
print(f"Effort: {effort:.2f}")
print(f"Total Fire: {total_fire}")