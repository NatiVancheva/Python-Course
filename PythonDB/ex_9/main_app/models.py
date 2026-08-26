from django.db import models


# Create your models here.
from django.db.models import F, Q
from datetime import timedelta as time_delta
from django.db.models import Avg, Count
from django.core.validators import MinValueValidator, MaxValueValidator
class RealEstateListingManager(models.Manager):
    def by_property_type(self, property_type):
        return self.filter(property_type=property_type)
    
    def in_price_range(self, min_price, max_price):
        return self.filter(price__gte=min_price, price__lte=max_price)
    
    def with_bedrooms(self, bedrooms):
        return self.filter(bedrooms=bedrooms)
    
    def popular_locations(self):
        top_two_locations = (
            self.values('location')
            .annotate(count=Count('id'))
            .order_by('-count')[:2]
        )
        return top_two_locations
    
class VideoGameManager(models.Manager):
    def games_by_genre(self, genre):
        return self.filter(genre=genre)
    
    def recently_released_games(self, year):
        return self.filter(release_year__gte=year)
    
    def highest_rated_games(self):
        highest_rating = self.aggregate(max_rating=models.Max('rating'))['max_rating']
        return self.filter(rating=highest_rating)
    
    def lowest_rated_games(self):
        lowest_rating = self.aggregate(min_rating=models.Min('rating'))['min_rating']
        return self.filter(rating=lowest_rating)
    
    def average_rating(self):
        return self.aggregate(avg_rating=models.Round(Avg('rating'), 1))['avg_rating'].order_by('-avg_rating')   

    

class RealEstateListing(models.Model):
    objects = RealEstateListingManager()

    PROPERTY_TYPE_CHOICES = [
        ('House', 'House'),
        ('Flat', 'Flat'),
        ('Villa', 'Villa'),
        ('Cottage', 'Cottage'),
        ('Studio', 'Studio'),
    ]

    property_type = models.CharField(max_length=100, choices=PROPERTY_TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    bedrooms = models.PositiveIntegerField()
    location = models.CharField(max_length=100)


class VideoGame(models.Model):
    objects = VideoGameManager()
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('RPG', 'RPG'),
        ('Adventure', 'Adventure'),
        ('Sports', 'Sports'),
        ('Strategy', 'Strategy'),
    ]

    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=100, choices=GENRE_CHOICES)
    release_year = models.PositiveIntegerField(validators=[MinValueValidator(1990), MaxValueValidator(2023)], message='The release year must be between 1990 and 2023')
    rating = models.DecimalField(max_digits=2,decimal_places=1, validators=[MinValueValidator(0.0), MaxValueValidator(10.0)], message='The rating must be between 0.0 and 10.0')

    def __str__(self):
        return self.title


class BillingInfo(models.Model):
    address = models.CharField(max_length=200)


class Invoice(models.Model):
    invoice_number = models.CharField(max_length=20, unique=True)
    billing_info = models.OneToOneField(BillingInfo, on_delete=models.CASCADE)

    def get_invoices_with_prefix(self, prefix):
        return Invoice.objects.filter(invoice_number__startswith=prefix)
    
    def get_invoices_sorted_by_number(self):
        return Invoice.objects.order_by('invoice_number')
    
    def get_invoice_with_billing_info(self, invoice_number: str):
        try:
            return self.select_related('billing_info').get(invoice_number=invoice_number)
        except Invoice.DoesNotExist:
            return None

class Technology(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()


class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    technologies_used = models.ManyToManyField(Technology, related_name='projects')

    def get_projects_using_technology(self):
        return self.prefetch_related('projects__technologies_used')


class Programmer(models.Model):
    name = models.CharField(max_length=100)
    projects = models.ManyToManyField(Project, related_name='programmers')

    def get_projects_with_technologies(self):
        return self.prefetch_related('projects__technologies')

class Task(models.Model):
    PRIORITIES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High')
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=20, choices=PRIORITIES)
    is_completed = models.BooleanField(default=False)
    creation_date = models.DateField()
    completion_date = models.DateField()

    def ongoing_high_priority_tasks(self):
        return self.filter(is_completed=False, priority='High', completion_date__gt=models.F('creation_date'))
    
    def completed_mid_priority_tasks(self):
        return self.filter(is_completed=True, priority='Medium')
    
    def search_tasks(self, query):
        return self.filter(models.Q(title__icontains=query) | models.Q(description__icontains=query))
    
    def recent_completed_tasks(self):
        return self.filter(is_completed=True, completion_date__gte=F('creation_date') - time_delta(days=7))


class Exercise(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    difficulty_level = models.PositiveIntegerField()
    duration_minutes = models.PositiveIntegerField()
    repetitions = models.PositiveIntegerField()

    def get_long_and_hard_exercises(self):
        return self.filter(models.Q(duration_minutes__gt=30) & models.Q(difficulty_level__gte=10))
    
    def get_short_and_easy_exercises(self):
        return self.filter(models.Q(duration_minutes__lt=15) & models.Q(difficulty_level__lte=5))
    
    def get_exercises_within_duration(self, min_duration, max_duration):
        return self.filter(duration_minutes__gte=min_duration, duration_minutes__lte=max_duration)
    
    def get_exercises_with_difficulty_and_repetitions(self, min_difficulty: int, min_repetitions: int):
        return self.filter(models.Q(difficulty_level__gte=min_difficulty) & models.Q(repetitions__gte=min_repetitions))
