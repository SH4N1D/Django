from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('predict/', views.predict, name='predict'),
    path('history/', views.history, name='history'),
    path('guide/', views.guide, name='guide'),
    path('history/export/', views.export_csv, name='export_csv'),
    path('history/clear/', views.delete_history, name='delete_history'),
]
