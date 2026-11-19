from django.shortcuts import render


def posts(request):
    return render(request, "post/posts.html")


def post(request):
    return render(request, "post/post.html")


def create_post(request):
    return render(request, "post/create-post.html")