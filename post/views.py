from django.shortcuts import get_object_or_404, render
from .models import Post
from django.utils import timezone

def posts(request):
    all_posts=Post.objects.filter(status="published").order_by("-created_at")
    posts=Post.objects.filter(status="published").order_by("-created_at")[:4]
    for post in all_posts:
        post.days_ago=(timezone.now()-post.created_at).days
        post.content=post.content[0:150].replace("Introduction"," ")+"......"
    for post in posts:
        post.days_ago=(timezone.now()-post.created_at).days
    return render(request, "post/posts.html",{"posts":posts,"all":all_posts})


def post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "post/post.html", {"post": post})


def create_post(request):
    return render(request, "post/create-post.html")