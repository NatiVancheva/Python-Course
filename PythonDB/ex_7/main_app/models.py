

from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db import models


class BaseCharacter(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    class Meta:
        abstract = True

class Mage(BaseCharacter):
    elemental_power = models.CharField(max_length=100)
    spellbook_type = models.CharField(max_length=100)

class Assassin(BaseCharacter):
    time_magic_mastery = models.CharField(max_length=100)
    temporal_shift_ability = models.CharField(max_length=100)

class DemonHunter(BaseCharacter):
    weapon_type = models.CharField(max_length=100)
    demon_slaying_ability = models.CharField(max_length=100)

class TimeMage(Mage):
    time_magic_mastery = models.CharField(max_length=100)
    temporal_shift_ability = models.CharField(max_length=100)

class Necromancer(Mage):
    raise_dead_ability = models.CharField(max_length=100)

class ViperAssassin(Assassin):
    venomous_strikers_mastery = models.CharField(max_length=100)
    venomous_bite_ability = models.CharField(max_length=100)

class ShadowbladeAssassin(Assassin):
    shadowstep_ability = models.CharField(max_length=100)

class VengeanceDemonHunter(DemonHunter):
    vengeance_mastery = models.CharField(max_length=100)
    retribution_ability = models.CharField(max_length=100)

class FelbladeDemonHunter(DemonHunter):
    felblade_mastery = models.CharField(max_length=100)


class UserProfile(models.Model):
    username = models.CharField(max_length=70)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True, null=True)

class Message(models.Model):
    sender = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='received_messages')
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now=True)
    is_read = models.BooleanField(default=False)

    def mark_as_read(self):
        self.is_read = True
        self.save()
    
    def reply_to_message(self, reply_content: str):
        return Message.objects.create(
            sender=self.recipient,
            recipient=self.sender,
            content=reply_content
        )
    
    def forward_message(self, receiver: UserProfile):
        return Message.objects.create(
            sender=self.sender,
            recipient=receiver,
            content=self.content
        )

class StudentIdField(models.PositiveBigIntegerField):
    def to_python(self, value):
        try:
            return super().to_python(value)
        except ValidationError:
            raise ValueError("Invalid input for student ID")
        
    def get_prep_value(self, value):
        self.to_python(value)
        if value <= 0:
            raise ValidationError("ID cannot be less than or equal to zero")
        return value

class Student(models.Model):
    name = models.CharField(max_length=100)
    student_id = StudentIdField()

class MaskedCreditCardField(models.CharField):

    def __init__(self, *args, **kwargs):
        kwargs['max_length'] = 20  # 16 digits + 3 dashes
        super().__init__(*args, **kwargs)

    def to_python(self, value):
        if not isinstance(value, str):
            raise ValidationError("The card number must be a string")

        if not value.isdigit():
            raise ValidationError("The card number must contain only digits")

        if len(value) != 16:
            raise ValidationError("The card number must be exactly 16 characters long")

        return f"****-****-****-{value[-4:]}"

class CreditCard(models.Model):
    card_owner = models.CharField(max_length=100)
    card_number = MaskedCreditCardField('max_length=20')

class Hotel(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    
class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    number = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField()
    total_guests = models.PositiveIntegerField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

    def clean(self):
        if self.total_guests > self.capacity:
            raise ValidationError("Total guests are more than the capacity of the room")
        
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
        return f"Room {self.number} created successfully."

class BaseReservation(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        abstract = True   

    def reservation_period(self):
        return (self.end_date - self.start_date).days
    
    def calculate_total_cost(self):
        return self.reservation_period() * self.room.price_per_night
    
    def get_overlapping_reservations(self, start_date, end_date):
        return self.__class__.objects.filter(
            room=self.room,
            start_date__lt=self.end_date,
            end_date__gt=self.start_date
        ).exclude(pk=self.pk)
    
    @property
    def is_available(self):
        return not self.get_overlapping_reservations(self.start_date, self.end_date).exists()
    def clean(self):
        if self.start_date >= self.end_date:
            raise ValidationError("Start date cannot be after or in the same end date")
        if not self.is_available:
            raise ValidationError(f"Room {self.room.number} cannot be reserved")

    @property
    def reservation_type(self):
        raise NotImplementedError()
    
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
        return f"{self.reservation_type} reservation for room {self.room.number}"
    
class RegularReservation(BaseReservation):
    @property
    def reservation_type(self):
        return "Regular"
    
class SpecialReservation(BaseReservation):
    @property
    def reservation_type(self):
        return "Special"
    
    def extend_reservation(self, days):
        new_end_date = self.end_date + timedelta(days=days)
        reservation = self.get_overlapping_reservations(self.start_date, new_end_date)
        if reservation.exists():
            raise ValidationError("Error during extending reservation")
        self.end_date = new_end_date
        self.save()

        # self.end_date += timedelta(days=days)
        # if not self.is_available:
        #     raise ValidationError("Error during extending reservation")
        # self.save()
        return f"Extended reservation for room {self.room.number} with {days} days"