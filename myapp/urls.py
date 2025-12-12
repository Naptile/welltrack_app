from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('', views.landing_page, name='index'),
    path('home/', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('add_sleep/', views.add_sleep, name='add_sleep'),
    path('add_water/', views.add_water, name='add_water'),
    path('add_activity/', views.add_activity, name='add_activity'),
    path('add_mood/', views.add_mood, name='add_mood'),
    path('profile/', views.profile, name='profile'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path('profile/weekly-summary/', views.weekly_summary, name='weekly_summary'),
    path('logout/', views.user_logout, name='logout'),
  
    ]

