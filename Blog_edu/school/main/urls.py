from django.urls import path
from . import views

urlpatterns = [
    path('', views.gallery, name='gallery'),
    path('student/<int:id>/', views.student_detail, name='student_detail'),
]
