from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('publish/', views.publish_article, name='publish_article'),
    path('special-dashboard/', views.special_dashboard, name='special_dashboard'),
]
