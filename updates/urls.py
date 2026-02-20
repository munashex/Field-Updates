from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('profile/<str:username>/', views.ProfileView.as_view(), name='profile'),
    path('update/new/', views.UpdateCreateView.as_view(), name='update_create'),
    path('update/<int:pk>/edit/', views.UpdateUpdateView.as_view(), name='update_edit'),
    path('update/<int:pk>/delete/', views.UpdateDeleteView.as_view(), name='update_delete'),
]
