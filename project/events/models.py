from django.db import models
from django.core.validators import MinValueValidator

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    category = models.ForeignKey(Category,on_delete=models.PROTECT)
    @property
    def available_seats(self):
        return max(0, self.capacity - self.registration_set.count())
    def __str__(self):
        return self.title
class Participant(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    def __str__(self):
        return self.first_name + " " + self.last_name
class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)
    attended = models.BooleanField(default=False)
    class Meta:
        constraints = [models.UniqueConstraint(fields=['event', 'participant'],name='unique_event_participant')]
    def __str__(self):
        return f"{self.participant} - {self.event}"                


