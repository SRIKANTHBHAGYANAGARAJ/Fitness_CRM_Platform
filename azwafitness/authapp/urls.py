from django.urls import path
from . import views
from django.contrib import admin 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home, name='Home'),
    path('about/', views.about, name='about'),  # Add this line
    path('signup', views.signup, name='signup'),
    path('login', views.handlelogin, name='handlelogin'),
    path('logout', views.handleLogout, name='handleLogout'),
    path('contact', views.contact, name='contact'),
    path('join', views.enroll, name='enroll'),
    path('profile', views.profile, name='profile'),
    path('gallery', views.gallery, name='gallery'),
    path('attendance', views.attendance, name='attendance'),
]