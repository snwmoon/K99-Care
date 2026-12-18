from django.urls import path

from . import views

app_name = "k99"
urlpatterns = [
    path("search/", views.search, name="garment-search"),
    path("questions/", views.questions, name="questions"),
]
