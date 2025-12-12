from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages 
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import SleepLogForm, WaterIntakeForm, ActivityLogForm, MoodLogForm,EditProfileForm
from .models import UserProfile 
from .models import SleepLog, WaterIntake, ActivityLog, MoodLog
from datetime import timedelta
from django.utils import timezone
from django.contrib.auth import logout
from .models import WeeklyStat




# Create your views here.
@login_required
def landing_page(request):
    # Filter using the correct field
    stats = WeeklyStat.objects.filter(profile=request.user.profile).order_by('-date')[:7]

    weekly_summary = {
        'workouts_completed': sum(s.workouts_completed for s in stats),
        'water_intake': sum(s.water_intake for s in stats),
        'sleep_hours': sum(s.sleep_hours for s in stats),
        'mood_score': round(sum(s.mood_score for s in stats) / len(stats), 1) if stats else 0
    }

    context = {
        'weekly_summary': weekly_summary
    }
    return render(request, 'index.html', context)


def home(request):
    user = request.user

    latest_sleep = SleepLog.objects.filter(user=user).order_by('-date')[:7]
    latest_water = WaterIntake.objects.filter(user=user).order_by('-date')[:7]
    latest_activity = ActivityLog.objects.filter(user=user).order_by('-date')[:7]
    latest_mood = MoodLog.objects.filter(user=user).order_by('-date')[:7]

    context = {
        'latest_sleep': latest_sleep,
        'latest_water': latest_water,
        'latest_activity': latest_activity,
        'latest_mood': latest_mood,
    }

    return render(request, 'home.html')   # we'll create templates/home.html next



def signup(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        # Create Django User
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        #  create a UserProfile linked to this user
        UserProfile.objects.create(user=user)

        messages.success(request, "Account created successfully")
        return redirect("login")

    return render(request, 'signup.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


@login_required
def add_sleep(request):
    if request.method == "POST":
        form = SleepLogForm(request.POST)
        if form.is_valid():
            sleep = form.save(commit=False)
            sleep.user = request.user
            sleep.save()
            return redirect('home')
    else:
        form = SleepLogForm()
    return render(request, 'add_sleep.html', {'form': form})


@login_required
def add_water(request):
    if request.method == "POST":
        form = WaterIntakeForm(request.POST)
        if form.is_valid():
            water = form.save(commit=False)
            water.user = request.user
            water.save()
            return redirect('home')
    else:
        form = WaterIntakeForm()
    return render(request, 'add_water.html', {'form': form})


@login_required
def add_activity(request):
    if request.method == "POST":
        form = ActivityLogForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.user = request.user
            activity.save()
            return redirect('home')
    else:
        form = ActivityLogForm()
    return render(request, 'add_activity.html', {'form': form})


@login_required
def add_mood(request):
    if request.method == "POST":
        form = MoodLogForm(request.POST)
        if form.is_valid():
            mood = form.save(commit=False)
            mood.user = request.user
            mood.save()
            return redirect('home')
    else:
        form = MoodLogForm()
    return render(request, 'add_mood.html', {'form': form})


@login_required
def profile(request):
    return render(request, 'profile.html', {
        "user": request.user
    })


@login_required
def edit_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = EditProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = EditProfileForm(instance=profile)

    return render(request, 'edit_profile.html', {'form': form})



@login_required
def weekly_summary(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    # Calculate the start of the week (Monday)
    today = timezone.now().date()
    start_of_week = today - timedelta(days=today.weekday())
    
    # Filter stats for this week
    stats = profile.weekly_stats.filter(date__gte=start_of_week)
    
    # Aggregate weekly totals
    total_workouts = sum(s.workouts_completed for s in stats)
    total_calories = sum(s.calories_burned for s in stats)
    total_steps = sum(s.steps for s in stats)
    
    context = {
        'total_workouts': total_workouts,
        'total_calories': total_calories,
        'total_steps': total_steps,
        'stats': stats,  # optional: pass individual stats too
    }
    
    return render(request, 'weekly_summary.html', context)



def user_logout(request):
    logout(request)
    messages.success(request, "You have successfully logged out.")
    return redirect('login')  # Redirect to your login page
