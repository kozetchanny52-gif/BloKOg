from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from . import views
from post.views import create_post as create_post_view
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("posts/", include("post.urls")),
    path("users/",views.users,name="users"),
    path("users/<int:user_id>/follow/", views.follow_user, name="follow_user"),
    path("about/", views.about, name="about"),
    path("profile/", views.profile, name="profile"),
    path("profile/<int:user_id>/", views.user_profile, name="user_profile"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path("register/", views.register, name="register"),
    path("create-profile",views.create_profile,name="create_profile"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
    path("create-post/", create_post_view, name="create-post"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)