from django.urls import path

from . import views

urlpatterns = [
    path("", views.posts, name="posts"),
    path("post/<slug:slug>/", views.post, name="post_detail"),
    path("post/<int:post_id>/like/", views.like_post, name="like_post"),
    path("post/<int:post_id>/dislike/", views.dislike_post, name="dislike_post"),
    path("create-post/", views.create_post, name="create-post"),
]
