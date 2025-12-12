from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone



# Create your models here.  


# 1. Sleep Tracking
class SleepLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    hours_slept = models.FloatField(help_text="Total hours of sleep")
    sleep_quality = models.IntegerField(
        choices=[(1, "Poor"), (2, "Fair"), (3, "Good"), (4, "Excellent")],
        default=3
    )

    def __str__(self):
        return f"{self.user.username} – {self.date} – {self.hours_slept}h"


# 2. Water Intake Tracking
class WaterIntake(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    cups = models.IntegerField(help_text="Number of cups of water")

    def __str__(self):
        return f"{self.user.username} – {self.date} – {self.cups} cups"


# 3. Physical Activity Tracking
class ActivityLog(models.Model):
    ACTIVITY_TYPES = [
        ("Walking", "Walking"),
        ("Running", "Running"),
        ("Cycling", "Cycling"),
        ("Gym", "Gym Workout"),
        ("Yoga", "Yoga"),
        ("Other", "Other"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    duration_minutes = models.IntegerField(help_text="Duration in minutes")

    def __str__(self):
        return f"{self.user.username} – {self.activity_type} – {self.duration_minutes}min"


# 4. Mood / Emotional Well-Being Tracking
class MoodLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    mood = models.CharField(
        max_length=20,
        choices=[
            ("Happy", "Happy"),
            ("Neutral", "Neutral"),
            ("Sad", "Sad"),
            ("Stressed", "Stressed"),
            ("Energetic", "Energetic"),
        ],
    )
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} – {self.date} – {self.mood}"


# 5. Optional: User Profile (add-ons)
# class UserProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     age = models.IntegerField(null=True, blank=True)
#     gender = models.CharField(
#         max_length=10,
#         choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")],
#         blank=True
#     )
#     height_cm = models.FloatField(null=True, blank=True)
#     weight_kg = models.FloatField(null=True, blank=True)

#     def __str__(self):
#         return f"Profile of {self.user.username}"




class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')  # ← REQUIRED
    full_name = models.CharField(max_length=200, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.user.username

class WeeklyStat(models.Model):
    profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='weekly_stats')
    date = models.DateField(default=timezone.now)
    workouts_completed = models.IntegerField(default=0)
    calories_burned = models.FloatField(default=0.0)
    steps = models.IntegerField(default=0)

    class Meta:
        ordering = ['-date']