from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name = 'add_Student'),
    path('low_cie_students/', views.low_cie_students, name = 'low_cie_students'),
]