from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Profile(models.Model):
    CITY_COUNTRY_CHOICES = [
        ("Bujumbura, Burundi", "Bujumbura, Burundi"),
        ("Pécs, Hungary", "Pécs, Hungary"),
        ("New York, United States", "New York, United States"),
        ("London, United Kingdom", "London, United Kingdom"),
        ("Paris, France", "Paris, France"),
        ("Tokyo, Japan", "Tokyo, Japan"),
        ("Berlin, Germany", "Berlin, Germany"),
        ("Dubai, United Arab Emirates", "Dubai, United Arab Emirates"),
        ("Sydney, Australia", "Sydney, Australia"),
        ("Toronto, Canada", "Toronto, Canada"),
        ("Rome, Italy", "Rome, Italy"),
        ("Singapore, Singapore", "Singapore, Singapore"),
    ]
    INTEREST_CHOICES = [
        ("technology", "Technology"),
        ("education", "Education"),
        ("lifestyle", "Lifestyle"),
        ("sport", "Sport"),
        ("entertainment", "Entertainment"),
    ]

    display_name=models.CharField(max_length=200,unique=True,verbose_name="user_display_name")
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    profile_picture = models.ImageField(
        upload_to="profile/",
        blank=True,
        default="profile/default-profile.png",
    )
    location=models.CharField(max_length=100,choices=CITY_COUNTRY_CHOICES)
    bio=models.TextField(max_length=500)
    interests=models.CharField(
        max_length=20,
        choices=INTEREST_CHOICES,
        blank=True,
    )
    def __str__(self):
        return f"{self.user.username}'s profile"
class Post(models.Model):
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]
    CATEGORY_CHOICES = [
        ("technology", "Technology"),
        ("education", "Education"),
        ("lifestyle", "Lifestyle"),
        ("sport", "Sport"),
        ("entertainment", "Entertainment"),
    ]
    title = models.CharField(max_length=200, verbose_name="Title")
    topic=models.CharField(max_length=50,verbose_name="post_topic")
    slug = models.SlugField(unique=True, blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to="posts/")
    category = models.CharField(max_length=13, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="draft")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            max_length = self._meta.get_field("slug").max_length
            base_slug = slugify(self.title) or "post"
            self.slug = base_slug[:max_length].rstrip("-") or "post"
            suffix = 2

            while type(self).objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                suffix_text = f"-{suffix}"
                self.slug = (
                    f"{base_slug[:max_length - len(suffix_text)].rstrip('-')}"
                    f"{suffix_text}"
                )
                suffix += 1

        super().save(*args, **kwargs)

class Like(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="likes"
    )
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="likes"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "post"],
                name="unique_user_post_like"
            )
        ]
class Dislike(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="dislikes"
    )
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="dislikes"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "post"],
                name="unique_user_post_dislike"
            )
        ]
class Comment(models.Model):
    content = models.TextField()
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
    )
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "post"],
                name="unique_user_post_comment"
            )
        ]
        
class Follow(models.Model):
    follower = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="followings"
    )
    following = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="followers"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["follower", "following"],
                name="unique_follower_following"
            )
        ]
class Bookmark(models.Model):
    user = models.ForeignKey(
            settings.AUTH_USER_MODEL,
            on_delete=models.CASCADE,
            related_name="bookmark"
        )
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name="bookmark")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "post"],
                name="unique_user_post_bookmark"
            )
        ]