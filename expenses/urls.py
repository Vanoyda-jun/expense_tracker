from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('<int:year>/', views.year_detail, name='year_detail'),
    path('<int:year>/<int:month>/', views.month_detail, name= 'month_detail'),
]