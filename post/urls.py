from django.urls import path

from . import views

urlpatterns = [
    path("", views.posts, name="posts"),
    path("post/<slug:slug>/", views.post, name="post"),
    path("create-post/", views.create_post, name="create-post"),
]
