import os
import django

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

# Import your models here

# Create queries within functions
from main_app.models import Artifact, HotelRoom, Pet, Location, Car, Task, Character
def create_pet(name, species):
    pet = Pet(name=name, species=species)
    pet.save()
    return f"{pet.name} is a very cute {pet.species}!"

def create_artifact(name, description, origin, age, is_magical):
    artifact = Artifact.objects.create(
        name=name,
        description=description,
        origin=origin,
        age=age,
        is_magical=is_magical
    )
    return f"The artifact {artifact.name} is {artifact.age} years old!"

def rename_artifact(artifact, new_name):
    if not artifact.is_magical and artifact.age > 250:
        artifact.name = new_name
        artifact.save()

def delete_all_artifacts():
    all = Artifact.objects.all()
    all.delete()

def show_all_locations():
    locations = Location.objects.all().order_by('-id')
    return '\n'.join(f"{location.name} has a population of {location.population}!" for location in locations)

def new_capital():
    first_location = Location.objects.first()
    first_location.is_capital = True
    first_location.save()

def get_capitals():
    capitals = Location.objects.filter(is_capital=True).values('name')
    return capitals

def delete_first_location():
    first_location = Location.objects.first()
    first_location.delete()

def apply_discount():
    cars = Car.objects.all()
    for car in cars:
        year_str = str(car.year)
        digit_sum = sum(int(digit) for digit in year_str if digit.isdigit())
        discount = (100 - digit_sum) / 100
        car.price_with_discount = car.price * discount
    Car.objects.bulk_update(cars, ['price_with_discount'])

def get_recent_cars():
    recent_cars = Car.objects.filter(year__gt=2020).values('model', 'price_with_discount') 
    return recent_cars

def delete_last_car():
    last_car = Car.objects.last()
    last_car.delete()

def show_unfinished_tasks():
    unfinished_tasks = Task.objects.filter(is_finished=False)
    return '\n'.join(f"Task - {task.title} needs to be done until {task.due_date}!" for task in unfinished_tasks)

def complete_odd_tasks():
    tasks = Task.objects.all()
    for task in tasks:
        if task.id % 2 != 0:
            task.is_finished = True
            task.save()

def encode_and_replace(text, task_title):
    encoded_text = ''.join(chr(ord(char) - 3) for char in text)
    Task.objects.filter(title=task_title).update(description=encoded_text)

def get_deluxe_rooms():
    deluxe_rooms = HotelRoom.objects.filter(room_type='Deluxe')
    even_rooms = [r for r in deluxe_rooms if r.room_number % 2 == 0]
    return '\n'.join(f"Deluxe room with number {room.room_number} costs {room.price_per_night}$ per night!" for room in even_rooms)

def increase_room_capacity():
    rooms = list(HotelRoom.objects.all().order_by('id'))

    for index, room in enumerate(rooms):
        if not room.is_reserved:
            continue

        if index == 0:
            room.capacity += room.id
        else:
            # Use the previous room by id order, regardless of reservation status.
            room.capacity += rooms[index - 1].capacity

    HotelRoom.objects.bulk_update(rooms, ['capacity'])


def reserve_first_room():
    first_room = HotelRoom.objects.first()
    first_room.is_reserved = True
    first_room.save()

def delete_last_room():
    last_room = HotelRoom.objects.last()
    if last_room and not last_room.is_reserved:
        last_room.delete()

def update_characters():
    characters = Character.objects.all()
    for character in characters:
        if character.class_name == 'Warrior':
            character.hit_points //= 2
            character.dexterity += 4
        elif character.class_name == 'Mage':
            character.level += 3
            character.intelligence -= 7
        elif character.class_name == 'Assassin' or character.class_name == 'Scout':
            character.inventory = "The inventory is empty"
    Character.objects.bulk_update(characters, ['hit_points', 'dexterity', 'level', 'intelligence', 'inventory'])

def fuse_characters(first_character: Character, second_character: Character):
    first_class_inventory = (
        "Bow of the Elven Lords, Amulet of Eternal Wisdom"
        if first_character.class_name in ['Mage', 'Scout']
        else "Dragon Scale Armor, Excalibur"
    )

    fused_character = Character.objects.create(
        name=f"{first_character.name} {second_character.name}",
        class_name='Fusion',
        level=(first_character.level + second_character.level) // 2,
        strength=int((first_character.strength + second_character.strength) * 1.2),
        dexterity=int((first_character.dexterity + second_character.dexterity) * 1.4),
        intelligence=int((first_character.intelligence + second_character.intelligence) * 1.5),
        hit_points=first_character.hit_points + second_character.hit_points,
        inventory=first_class_inventory
    )

    first_character.delete()
    second_character.delete()

    return fused_character

def grand_dexterity():
    Character.objects.update(dexterity=30)

def grand_intelligence():
    Character.objects.update(intelligence=40)

def grand_strength():
    Character.objects.update(strength=50)

def delete_characters():
    characters = Character.objects.filter(inventory="The inventory is empty")
    characters.delete()
    