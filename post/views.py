from django.shortcuts import get_object_or_404, render, redirect
from django.db.models import Count
from blog.forms import PostForm
from .models import Post,Like,Dislike
from django.utils import timezone

def posts(request):
    all_posts = list(
        Post.objects.filter(status="published")
        .annotate(
            like_count=Count("likes", distinct=True),
            dislike_count=Count("dislikes", distinct=True),
        )
        .order_by("-created_at")
    )
    for post in all_posts:
        post.days_ago=(timezone.now()-post.created_at).days
        post.content=post.content[0:150]+"......"
    posts = all_posts[:4]
    return render(request, "post/posts.html",{"posts":posts,"all":all_posts})


def post(request, slug):
    post = get_object_or_404(
        Post.objects.annotate(
            like_count=Count("likes", distinct=True),
            dislike_count=Count("dislikes", distinct=True),
        ),
        slug=slug,
    )
    return render(request, "post/post.html", {"post": post})


def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("post_detail", slug=post.slug)
    else:
        form = PostForm()
    return render(request, "post/create-post.html", {"form": form})
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    user = request.user

    if Like.objects.filter(user=user, post=post).exists():
        Like.objects.filter(user=user, post=post).delete()
    else:
        Like.objects.create(user=user, post=post)
    return redirect("post_detail", slug=post.slug)


def dislike_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    user = request.user

    if Dislike.objects.filter(user=user, post=post).exists():
        Dislike.objects.filter(user=user, post=post).delete()
    else:
        Dislike.objects.create(user=user, post=post)
    return redirect("post_detail", slug=post.slug)