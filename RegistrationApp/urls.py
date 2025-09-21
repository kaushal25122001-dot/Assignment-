from django.contrib import admin
from django.urls import path
from userform import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.register, name='register'),
    path('success/<int:user_id>/', views.success, name='success'),
]
