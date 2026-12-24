from django.shortcuts import get_object_or_404, render,redirect
from django.db.models import Count
from django.http import HttpResponseNotFound, JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from blog.forms import PostForm
from .models import Post, Like, Dislike, Comment, Follow,Bookmark
from django.utils import timezone
from post import models
from .serializers import PostSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
def posts(request):
    all_posts = list(
        Post.objects.filter(status="published")
        .annotate(
            like_count=Count("likes", distinct=True),
            comment_count=Count("comments", distinct=True),
            dislike_count=Count("dislikes", distinct=True),
        )
        .order_by("-created_at")
    )
    for post in all_posts:
        post.days_ago=(timezone.now()-post.created_at).days
        post.content=post.content[0:150]+"......"
        post.is_following = (
            request.user.is_authenticated
            and Follow.objects.filter(follower=request.user, following=post.author).exists()
        )
        post.is_bookmark=(request.user.is_authenticated and Bookmark.objects.filter(user=request.user,post=post).exists())
    posts = all_posts[:4]
    return render(request, "post/posts.html",{"posts":posts,"all":all_posts})


def post(request, slug):
    comments = list(
        Comment.objects.filter(post__slug=slug).order_by("-created_at")
    )
    for comment in comments:
        comment.days_ago = (timezone.now() - comment.created_at).days
    post = get_object_or_404(
        Post.objects.annotate(
            like_count=Count("likes", distinct=True),
            dislike_count=Count("dislikes", distinct=True),
            comment_count=Count("comments", distinct=True),
        ),
        slug=slug,
    )
    is_following = (
        request.user.is_authenticated
        and Follow.objects.filter(
            follower=request.user,
            following=post.author,
        ).exists()
    )
    is_liked = (
        request.user.is_authenticated
        and Like.objects.filter(user=request.user, post=post).exists()
    )
    is_disliked = (
        request.user.is_authenticated
        and Dislike.objects.filter(user=request.user, post=post).exists()
    )
    is_bookmark = (
        request.user.is_authenticated
        and Bookmark.objects.filter(user=request.user, post=post).exists()
    )
    return render(
        request,
        "post/post.html",
        {
            "post": post,
            "comments": comments,
            "is_following": is_following,
            "is_liked": is_liked,
            "is_disliked": is_disliked,
            "is_bookmark": is_bookmark,
        },
    )
@login_required(login_url="login")
def create_post(request):
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.status = "published"
            post.save()
            messages.success(request, "Post created successfully")
            return redirect("create-post")
    else:
        form = PostForm()
    return render(request, "post/create-post.html", {"form": form})
@login_required(login_url="login")
@require_POST
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    user = request.user

    liked = Like.objects.filter(user=user, post=post).exists()
    if liked:
        Like.objects.filter(user=user, post=post).delete()
    else:
        Like.objects.create(user=user, post=post)
    return JsonResponse(
        {
            "active": not liked,
            "count": Like.objects.filter(post=post).count(),
        }
    )

@login_required(login_url="login")
@require_POST
def dislike_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    user = request.user

    disliked = Dislike.objects.filter(user=user, post=post).exists()
    if disliked:
        Dislike.objects.filter(user=user, post=post).delete()
    else:
        Dislike.objects.create(user=user, post=post)
    return JsonResponse(
        {
            "active": not disliked,
            "count": Dislike.objects.filter(post=post).count(),
        }
    )
@login_required(login_url="login")
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        content = request.POST.get("content", "").strip()
        if content:
            Comment.objects.create(content=content, user=request.user, post=post)
    return redirect("post_detail", slug=post.slug)
@login_required(login_url="login")
@require_POST
def add_bookmark(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    user=request.user
    is_bookmark= Bookmark.objects.filter(user=user,post=post).exists()
    if is_bookmark:
        Bookmark.objects.filter(user=user,post=post).delete()
    else:
        Bookmark.objects.create(user=user,post=post)
    return JsonResponse({"bookmarked": not is_bookmark})


@login_required(login_url="login")
def follow(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.author != request.user:
        relation = Follow.objects.filter(
            follower=request.user,
            following=post.author,
        )
        if relation.exists():
            relation.delete()
        else:
            Follow.objects.create(follower=request.user, following=post.author)
    return redirect("post_detail", slug=post.slug)
def search_post(request):
    query=request.GET.get("searched_post")
    if not query:
        return redirect("posts")
    searched_post=Post.objects.filter(title__iexact=query).first()
    if searched_post is None:
        return redirect("posts")
    return redirect("post_detail", slug=searched_post.slug)
@api_view(["GET"])
def JsonPosts(request):
    if request.method == "GET":
        posts=Post.objects.all()
        serializer=PostSerializer(posts,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    else:
        return Response({"error":"Method not allowed"},status=status.HTTP_405_METHOD_NOT_ALLOWED)