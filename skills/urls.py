from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('skill/<int:pk>/', views.skill_detail, name='skill_detail'),
    path('skill/add/', views.skill_create, name='skill_create'),
    path('skill/<int:pk>/update/', views.skill_update, name='skill_update'),
    path('skill/<int:pk>/delete/', views.skill_delete, name='skill_delete'),
    
    # Dashboard and Bookings
    path('dashboard/', views.dashboard, name='dashboard'),
    path('booking/<int:pk>/status/<str:status>/', views.update_booking_status, name='update_booking_status'),
    
    # Auth
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
