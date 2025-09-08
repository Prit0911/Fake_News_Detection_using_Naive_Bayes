from django.contrib import admin
from django.urls import path
from FakeNewsDetector import views
urlpatterns = [
    path('',views.home,name='home'),
]