# messaging/urls.py
from django.urls import path
from . import views

app_name = "messaging"

urlpatterns = [
    path("", views.message_list, name="message_list"),
    path("new/", views.message_create, name="message_create"),
]
