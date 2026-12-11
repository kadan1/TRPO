from django.urls import path
from . import views

urlpatterns = [
    path("articles", views.articles),
    path("articles/create", views.create_article),
    path("articles/<int:id>/edit", views.edit_article),
]
