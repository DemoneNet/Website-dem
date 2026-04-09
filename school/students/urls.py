from django.urls import path
from .views import (
    public_dog_list,
    dog_detail,
    admin_dog_list,
    edit_dog,
    delete_dog,
    register,
    user_login,
    user_logout,
)

urlpatterns = [
    path('', public_dog_list, name='public_dog_list'),
    path('dogs/', public_dog_list, name='dog_list'),
    path('dogs/<int:id>/', dog_detail, name='dog_detail'),
    path('admin/dogs/', admin_dog_list, name='admin_dog_list'),
    path('admin/dogs/edit/<int:id>/', edit_dog, name='edit_dog'),
    path('admin/dogs/delete/<int:id>/', delete_dog, name='delete_dog'),
    path('login/', user_login, name='login'),
    path('register/', register, name='register'),
    path('logout/', user_logout, name='logout'),
]
