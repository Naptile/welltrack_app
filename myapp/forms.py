from django import forms
from .models import SleepLog, WaterIntake, ActivityLog, MoodLog
from .models import UserProfile

class SleepLogForm(forms.ModelForm):
    class Meta:
        model = SleepLog
        fields = ['date', 'hours_slept', 'sleep_quality']


class WaterIntakeForm(forms.ModelForm):
    class Meta:
        model = WaterIntake
        fields = ['date', 'cups']


class ActivityLogForm(forms.ModelForm):
    class Meta:
        model = ActivityLog
        fields = ['date', 'activity_type', 'duration_minutes']


class MoodLogForm(forms.ModelForm):
    class Meta:
        model = MoodLog
        fields = ['date', 'mood', 'notes']



class EditProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['full_name', 'bio', 'age', 'gender']

        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'input'}),
            'bio': forms.Textarea(attrs={'class': 'input'}),
            'age': forms.NumberInput(attrs={'class': 'input'}),
            'gender': forms.Select(attrs={'class': 'input'}, choices=[
                ('Male', 'Male'),
                ('Female', 'Female'),
                ('Other', 'Other')
            ])
        }

