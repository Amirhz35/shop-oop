from django.urls import path
from . import views

app_name = 'auth_app'

urlpatterns = [
    path('register/', views.UserRegistrationAPIView.as_view(), name='register'),
    path('login/', views.UserLoginAPIView.as_view(), name='login'),
    path('profile/', views.UserProfileAPIView.as_view(), name='profile'),
]
