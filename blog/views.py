from typing import List

from django.contrib import messages
from django.contrib.auth import (
    authenticate,
    get_user_model,
    login as auth_login,
    logout as auth_logout,
)
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from post.models import Bookmark, Follow, Post, Profile
from .forms import Profile as ProfileForm
from .forms import RegistrationForm


def home(request):
    return render(request, "home.html")
@login_required(login_url="login")
def users(request):
    search_term = request.GET.get("searched_user", "").strip()
    users = get_user_model().objects.filter(
        profile__isnull=False
    ).select_related("profile").order_by("username")
    if request.user.is_authenticated:
        users = users.exclude(pk=request.user.pk)
    if search_term:
        users = users.filter(
            Q(username__icontains=search_term)
            | Q(profile__display_name__icontains=search_term)
        )

    followed_user_ids = set()
    if request.user.is_authenticated:
        followed_user_ids = set(
            request.user.followings.values_list("following_id", flat=True)
        )
    return render(
        request,
        "users.html",
        {
            "users": users,
            "search_term": search_term,
            "followed_user_ids": followed_user_ids,
        },
    )

def about(request):
    return render(request, "about.html")

@login_required
def profile(request):
    profile = Profile.objects.filter(user=request.user).first()
    if profile is None:
        return redirect("create_profile")

    return _render_profile(request, request.user, profile, is_own_profile=True)


def user_profile(request, user_id):
    profile = get_object_or_404(
        Profile.objects.select_related("user"),
        user_id=user_id,
    )
    is_own_profile = (
        request.user.is_authenticated and request.user.pk == profile.user_id
    )
    return _render_profile(request, profile.user, profile, is_own_profile)


def _render_profile(request, profile_user, profile, is_own_profile):
    post_cards = Post.objects.annotate(
        like_count=Count("likes", distinct=True),
        comment_count=Count("comments", distinct=True),
        dislike_count=Count("dislikes", distinct=True),
    ).filter(author=profile_user)
    if not is_own_profile:
        post_cards = post_cards.filter(status="published")
    posts = list(post_cards.order_by("-created_at"))
    saved_posts = []
    if is_own_profile:
        saved_posts = list(
            Post.objects.annotate(
                like_count=Count("likes", distinct=True),
                comment_count=Count("comments", distinct=True),
                dislike_count=Count("dislikes", distinct=True),
            )
            .filter(bookmark__user=profile_user)
            .order_by("-bookmark__created_at")
        )
        bookmarked_post_ids = {post.pk for post in saved_posts}
    elif request.user.is_authenticated:
        bookmarked_post_ids = set(
            Bookmark.objects.filter(
                user=request.user,
                post__in=posts,
            ).values_list("post_id", flat=True)
        )
    else:
        bookmarked_post_ids = set()
    current_time = timezone.now()
    for post in posts:
        post.is_bookmark = post.pk in bookmarked_post_ids
    for post in posts + saved_posts:
        post.days_ago = (current_time - post.created_at).days
        post.content_preview = post.content[:150] + "......"
    context = {
        "username": profile_user.username,
        "display_name": profile.display_name,
        "profile_photo": profile.profile_picture,
        "bio": profile.bio,
        "location": profile.location,
        "interest": profile.interests,
        "email": profile_user.email if is_own_profile else "",
        "is_own_profile": is_own_profile,
        "posts": posts,
        "saved_posts": saved_posts,
        "post_count": len(posts),
        "followers_count": profile_user.followers.count(),
        "followings_count": profile_user.followings.count(),
    }
    return render(request, "profile.html", context)


@login_required
@require_POST
def follow_user(request, user_id):
    target_user = get_object_or_404(get_user_model(), pk=user_id)
    if target_user.pk != request.user.pk:
        relation = Follow.objects.filter(
            follower=request.user,
            following=target_user,
        )
        if relation.exists():
            relation.delete()
        else:
            Follow.objects.create(follower=request.user, following=target_user)

    next_url = request.POST.get("next", "")
    if next_url and url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(next_url)
    return redirect("users")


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
