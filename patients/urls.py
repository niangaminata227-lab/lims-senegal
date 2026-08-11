from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.page_login, name='login'),
    path('logout/', views.page_logout, name='logout'),
    path('', views.accueil, name='accueil'),
    path('patients/', views.liste_patients, name='liste_patients'),
    path('patients/nouveau/', views.ajouter_patient, name='ajouter_patient'),
    path('patients/<int:pk>/', views.detail_patient, name='detail_patient'),
]