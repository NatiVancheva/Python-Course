import os
import django

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

# Import your models here

# Create queries within functions
from main_app import models
from datetime import date, timedelta
from main_app.models import Artist, Author, Book, DrivingLicense, Song, Product, Review, Driver, Owner, Car, Registration
def show_all_authors_with_their_books():
    authors = Author.objects.all()
    books = Book.objects.filter(author__in=authors).order_by('author__name')
    return '\n'.join(f"{books.author.name} has written - {', '.join(book.title for book in books)}")

def delete_all_authors_without_books():
    authors_without_books = Author.objects.filter(book__isnull=True)
    authors_without_books.delete()

def add_song_to_artist(artist_name, song_title):
    artist = Artist.objects.get(name=artist_name)
    song = Song.objects.get(title=song_title)
    artist.song.add(song)
    artist.save()

def get_songs_by_artists(artist_name):
    songs = Song.objects.filter(artists__name=artist_name).order_by('-id')
    return songs

def remove_song_from_artist(artist_name, song_title):
    artist = Artist.objects.get(name=artist_name)
    song = Song.objects.get(title=song_title)
    artist.songs.remove(song)
    artist.save()

def calculate_average_rating_for_product_by_name(product_name):
    product = Product.objects.filter(name=product_name)
    reviews = Review.objects.filter(product__in=product)
    if reviews.exists():
        average_rating = reviews.aggregate(models.Avg('rating'))['rating__avg']
        return average_rating
    else:
        return None
    
def get_reviews_with_high_rating(threshold):
    reviews = Review.objects.filter(rating__gt=threshold).order_by('-rating')
    return reviews

def get_products_with_no_reviews():   
    products = Product.objects.filter(reviews__isnull=True).order_by('-name')
    return products

def delete_products_without_reviews():
    products_without_reviews = Product.objects.filter(reviews__isnull=True)
    products_without_reviews.delete()

def calculate_licenses_expiration_dates():
    licenses = DrivingLicense.objects.all().order_by('-license_number')
    expiration_date = licenses.issue_date + timedelta(days=365)
    return '\n'.join(f"License with number: {license.license_number} expires on {expiration_date}" for license in licenses)

def get_drivers_with_expired_licenses(due_date: date):
    expired_licenses = DrivingLicense.objects.filter(issue_date__lt=due_date)
    drivers = Driver.objects.filter(license__in=expired_licenses)
    return drivers

def register_car_by_owner(owner: Owner):
    registration = Registration.objects.filter(car__isnull=True).first()
    car = Car.objects.filter(registration__isnull=True).first()
    if registration or not car:
        return "No available registration or car for the owner."
    car.registration = registration
    car.owner = owner
    car.save()
    registration.save()
    return f"Successfully registered {car.model} to {owner.name} with registration number {registration.registration_number}."