from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from .views import delete_guia, home, edit_guia, guia_historial



urlpatterns = [
    path("", home, name="home"),
    path("delete_guia/<int:guia_id>/", delete_guia, name="delete_guia"),
    path("edit_guia/<int:guia_id>/", edit_guia, name="edit_guia"),
    path("guia_historial/<int:guia_id>/", guia_historial, name="guia_historial")
]