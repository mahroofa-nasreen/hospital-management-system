from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.home, name='homepage'),
    path('department/', views.department_list, name='department'),
    path('doctorlist/', views.doctors_list, name='doctorlist'),
    path('patient/', views.patient_list, name='patient'),
    path('register/', views.Registration, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

]
