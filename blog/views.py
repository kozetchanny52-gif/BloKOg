from django.contrib import messages
from django.contrib.auth import (
    authenticate,
    get_user_model,
    login as auth_login,
    logout as auth_logout,
)
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from post.models import Post, Profile
from .forms import Profile as ProfileForm
from .forms import RegistrationForm


def home(request):
    return render(request, "home.html")


def users(request):
    return render(request, "users.html")

def about(request):
    return render(request, "about.html")

@login_required
def profile(request):
    profile = Profile.objects.filter(user=request.user).first()
    if profile is None:
        return redirect("create_profile")

    post_cards = Post.objects.annotate(
        like_count=Count("likes", distinct=True),
        comment_count=Count("comments", distinct=True),
        dislike_count=Count("dislikes", distinct=True),
    )
    posts = list(post_cards.filter(author=request.user).order_by("-created_at"))
    saved_posts = list(
        post_cards.filter(bookmark__user=request.user).order_by("-bookmark__created_at")
    )
    bookmarked_post_ids = {post.pk for post in saved_posts}
    current_time = timezone.now()
    for post in posts:
        post.is_bookmark = post.pk in bookmarked_post_ids
    for post in posts + saved_posts:
        post.days_ago = (current_time - post.created_at).days
        post.content_preview = post.content[:150] + "......"
    context={
        "username":request.user.username,
        "display_name":profile.display_name,
        "profile_photo":profile.profile_picture,
        "bio":profile.bio,
        "location":profile.location,
        "interest":profile.interests,
        "posts":posts,
        "saved_posts":saved_posts,
        "post_count":len(posts),
        "followers_count":request.user.followers.count(),
        "followings_count":request.user.followings.count(),
    }
    return render(request, "profile.html", context)


@require_POST
def logout(request):
    auth_logout(request)
    return redirect("home")
def login(request):
    username = ""
    email = ""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        User = get_user_model()

        matching_user = None
        if username and email:
            matching_user = User.objects.filter(
                username__iexact=username,
                email__iexact=email,
            ).first()

        if matching_user is not None:
            user = authenticate(
                request,
                username=matching_user.get_username(),
                password=password
            )
            if user is not None:
                auth_login(request, user)
                profile = Profile.objects.filter(user=request.user).first()
                if profile is None:
                    return redirect("create_profile")
                return redirect("home")
        messages.error(request,"Invalid username, email or password.")
    return render(request, "login.html", {"username": username, "email": email})


def register(request):
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Account created successfully. You can now log in.")
        return redirect("login")
    return render(request, "register.html", {"form": form})

@login_required
def create_profile(request):
    existing_profile = Profile.objects.filter(user=request.user).first()
    if existing_profile is not None:
        return redirect("edit_profile")

    form = ProfileForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        profile = form.save(commit=False)
        profile.user = request.user
        profile.save()
        return redirect("home")

    return render(request, "create-profile.html", {"form": form})

@login_required
def edit_profile(request):
    profile = Profile.objects.filter(user=request.user).first()
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)

    if request.method == "POST" and form.is_valid():
        profile = form.save(commit=False)
        profile.user = request.user
        profile.save()
        return redirect("profile")
    
    return render(request, "edit-profile.html", {"form": form})
