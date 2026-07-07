from django.urls import path
from . import views

urlpatterns = [
    path("track/", views.track, name="track"),
    path("track/<str:token>/", views.track, name="track_token"),
]