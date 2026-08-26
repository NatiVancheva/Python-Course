import os
from typing import List
import django

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

# Import your models
# Create and check models
# Run and print your queries

from main_app.models import ChessPlayer, Meal, Dungeon, Workout, ArtworkGallery, Laptop

def show_highest_rated_art():
    highest_rated_art = ArtworkGallery.objects.order_by('-rating', 'id').first()
    return f"{highest_rated_art.art_name} is the highest-rated art with a {highest_rated_art.rating} rating!" 

def bulk_create_arts(first_art, second_art):
    new_arts = ArtworkGallery.objects.bulk_create([first_art, second_art])
    
def delete_negative_rated_arts():
    negative_rated_arts = ArtworkGallery.objects.filter(rating__lt=0)
    negative_rated_arts.delete()

def show_the_most_expensive_laptop():
    most_expensive_laptop = Laptop.objects.order_by('-price', 'id').first()
    return f"{most_expensive_laptop.brand} is the most expensive laptop available for{most_expensive_laptop.price}$!"

def bulk_create_laptops(args: List[Laptop]):
    Laptop.objects.bulk_create(args)

def update_to_512_GB_storage():
    laptops_to_update = Laptop.objects.filter(brand__in=['Asus', 'Lenovo'])
    laptops_to_update.update(storage=512)

def update_to_16_GB_memory():
    laptops_to_update = Laptop.objects.filter(brand__in=['Dell', 'Apple', 'Acer'])
    laptops_to_update.update(memory=16)

def update_operation_systems():
    update_to_windows = Laptop.objects.filter(brand='Asus').update(operation_system='Windows')
    update_to_MacOS = Laptop.objects.filter(brand='Apple').update(operation_system='MacOS')
    update_to_Linux = Laptop.objects.filter(brand__in=['Acer', 'Dell']).update(operation_system='Linux')
    update_to_ChromeOS = Laptop.objects.filter(brand='Lenovo').update(operation_system='Chrome OS')

def delete_inexpensive_laptops():
    inexpensive_laptops = Laptop.objects.filter(price__lt=1200).delete()

def bulk_create_chess_players(args: List[ChessPlayer]):
    ChessPlayer.objects.bulk_create(args)

def delete_chess_players():
    ChessPlayer.objects.filter(title='no title').delete()

def change_chess_games_won():
    won_games = ChessPlayer.objects.filter(title="GM").update(games_won=30)

def change_chess_games_lost():
    lost_games = ChessPlayer.objects.filter(title='no title').update(games_lost=25)

def change_chess_games_drawn():
    drawn_games = ChessPlayer.objects.update(games_drawn=10)

def grand_chess_title_GM():
    GM_players = ChessPlayer.objects.filter(rating__gte=2400).update(title="GM")

def grand_chess_title_IM():
    IM_players = ChessPlayer.objects.filter(rating__range=(2300, 2399)).update(title="IM")

def grand_chess_title_FM():
    FM_players = ChessPlayer.objects.filter(rating__range=(2200, 2299)).update(title="FM")

def grand_chess_title_regular_player():
    regular_players = ChessPlayer.objects.filter(rating__range=(0, 2199)).update(title="regular player")

def set_new_chefs():
    update_breakfast = Meal.objects.filter(meal_type='Breakfast').update(chef='Gordon Ramsay')
    update_lunch = Meal.objects.filter(meal_type='Lunch').update(chef='Julia Child')
    update_dinner = Meal.objects.filter(meal_type='Dinner').update(chef='Jamie Oliver')
    update_snack = Meal.objects.filter(meal_type='Snack').update(chef='Thomas Keller')

def set_new_preparation_times():
    update_breakfast = Meal.objects.filter(meal_type='Breakfast').update(preparation_time=10)
    update_lunch = Meal.objects.filter(meal_type='Lunch').update(preparation_time=12)
    update_dinner = Meal.objects.filter(meal_type='Dinner').update(preparation_time=15)
    update_snack = Meal.objects.filter(meal_type='Snack').update(preparation_time=5)

def update_low_calorie_meals():
    low_calories_meals = Meal.objects.filter(meal_type__in=['Breakfast', 'Dinner']).update(calories=400)

def update_high_calorie_meals():
    high_calories_meals = Meal.objects.filter(meal_type__in=['Lunch', 'Snack']).update(calories=700)

def delete_lunch_and_snack_meals():
    lunch_and_snack_meals = Meal.objects.filter(meal_type__in=['Lunch', 'Snack']).delete()

def show_hard_dungeons():
    hard_dungeons = Dungeon.objects.filter(difficulty='Hard').order_by('-location')
    return '\n'.join([f"{dungeon.name} is guarded by {dungeon.boss_name} who has {dungeon.boss_health} health points!" for dungeon in hard_dungeons])

def bulk_create_dungeons(args: List[Dungeon]):
    Dungeon.objects.bulk_create(args)

def update_dungeon_names():
    update_easy_dungeons = Dungeon.objects.filter(difficulty='Easy').update(name='The Erased Tombs')
    update_medium_dungeons = Dungeon.objects.filter(difficulty='Medium').update(name='The Coral Labyrinth')
    update_hard_dungeons = Dungeon.objects.filter(difficulty='Hard').update(name='The Lost Haunt')

def update_dungeon_bosses_health():
    update_boss_health = Dungeon.objects.exclude(difficulty='Easy').update(boss_health=500)

def update_dungeon_recommended_levels():
    update_recommended_levels = Dungeon.objects.filter(difficulty='Easy').update(recommended_level=25)
    update_recommended_levels = Dungeon.objects.filter(difficulty='Medium').update(recommended_level=50)
    update_recommended_levels = Dungeon.objects.filter(difficulty='Hard').update(recommended_level=75)

def update_dungeon_rewards():
    update_reward_1 = Dungeon.objects.filter(boss_health=500).update(reward='1000 Gold')
    update_reward_2 = Dungeon.objects.filter(location__startswith='E').update(reward='New dungeon unlocked')
    update_reward_3 = Dungeon.objects.filter(location__endswith='s').update(reward='Dragonheart Amulet')

def set_new_locations():
    update_location_1 = Dungeon.objects.filter(recommended_level=25).update(location='Enchanted Maze')
    update_location_2 = Dungeon.objects.filter(recommended_level=50).update(location='Grimstone Mines')
    update_location_3 = Dungeon.objects.filter(recommended_level=75).update(location='Shadowed Abyss')

def show_workouts():
    workouts = Workout.objects.filter(workout_type__in=['Calisthenics', 'CrossFit']).order_by('id')
    return '\n'.join(f"{workout.name} from {workout.workout_type} type has {workout.difficulty} difficulty!" for workout in workouts)

def get_high_difficulty_cardio_workouts():
    high_difficulty_cardio_workouts = Workout.objects.filter(workout_type='Cardio', difficulty='High').order_by('instructor')
    return high_difficulty_cardio_workouts

def set_new_instructors():
    update_instructor_1 = Workout.objects.filter(workout_type='Cardio').update(instructor='John Smith')
    update_instructor_2 = Workout.objects.filter(workout_type='Strength').update(instructor='Michael Williams')
    update_instructor_3 = Workout.objects.filter(workout_type='Yoga').update(instructor='Emily Johnson')
    update_instructor_4 = Workout.objects.filter(workout_type='CrossFit').update(instructor='Sarah Davis')
    update_instructor_5 = Workout.objects.filter(workout_type='Calisthenics').update(instructor='Chris Heria')

def set_new_duration_times():
    update_duration_1 = Workout.objects.filter(instructor='John Smith').update(duration='15 minutes')
    update_duration_2 = Workout.objects.filter(instructor='Michael Williams').update(duration='1 hour')
    update_duration_3 = Workout.objects.filter(instructor='Emily Johnson').update(duration='1 hour and 30 minutes')
    update_duration_4 = Workout.objects.filter(instructor='Sarah Davis').update(duration='30 minutes')
    update_duration_5 = Workout.objects.filter(instructor='Chris Heria').update(duration='45 minutes')

def delete_workouts():
    workouts_to_delete = Workout.objects.filter(workout_type__in=['Strength', 'Calisthenics'])
    workouts_to_delete.delete()

