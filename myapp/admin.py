from django.contrib import admin
from .models import UserProfile
from .models import SleepLog, WaterIntake, ActivityLog, MoodLog, UserProfile

# Register your models here.

admin.site.register(SleepLog)
admin.site.register(WaterIntake)
admin.site.register(ActivityLog)
admin.site.register(MoodLog)
admin.site.register(UserProfile)