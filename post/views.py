from django.shortcuts import get_object_or_404, render
from .models import Post
from django.utils import timezone

def posts(request):
    posts=Post.objects.filter(status="published").order_by("-created_at")[:4]
    for post in posts:
        post.days_ago=(timezone.now()-post.created_at).days
    return render(request, "post/posts.html",{"posts":posts})


def post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "post/post.html", {"post": post})


def create_post(request):
    return render(request, "post/create-post.html")