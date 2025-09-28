from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # User CRUD operations
    path('users/', views.user_list, name='user_list'),
    path('users/create/', views.user_create, name='user_create'),
    path('users/<int:user_id>/', views.user_detail, name='user_detail'),
    path('users/<int:user_id>/update/', views.user_update, name='user_update'),
    path('users/<int:user_id>/delete/', views.user_delete, name='user_delete'),
    
    # AJAX endpoints
    path('users/<int:user_id>/delete-ajax/', views.user_delete_ajax, name='user_delete_ajax'),
]
