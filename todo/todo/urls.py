from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home),
    path('complete/<int:id>/', views.complete_task),
    path('delete/<int:id>/', views.delete_task),

    path('login/', views.login_view),
    path('logout/', views.logout_view),
    path('register/', views.register_view),
    path('update/<int:id>/', views.update_task),
]