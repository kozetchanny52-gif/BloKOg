from django.urls import path

from . import views

urlpatterns = [
    path("", views.posts, name="posts"),
    path("post/<slug:slug>/", views.post, name="post_detail"),
    path("post/<int:post_id>/like/", views.like_post, name="like_post"),
    path("post/<int:post_id>/dislike/", views.dislike_post, name="dislike_post"),
    path("create-post/", views.create_post, name="create-post"),
    path("post/<int:post_id>/follow/", views.follow, name="follow"),
    path("post/<int:post_id>/follow-from-carousel/", views.follow, name="follow-from-carousel"),
    path("post/<int:post_id>/add_comment/", views.add_comment, name="add_comment"),
    path("search_post/",views.search_post,name="search_post"),
    path("api/posts/", views.JsonPosts, name="json_posts"),
]
