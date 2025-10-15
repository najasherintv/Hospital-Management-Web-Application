from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('booking/', views.booking, name='booking'),
    path('doctors/', views.doctors, name='doctors'),
    path('department/', views.department, name='department'),
    path('contact/', views.contact, name='contact'),

    path('register/',views.register_user, name='register'),
    path('login/',views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
]
