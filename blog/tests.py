from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from post.models import Bookmark, Dislike, Follow, Like, Post, Profile


class UserDirectoryTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.viewer = User.objects.create_user(
            username="viewer",
            email="viewer@example.com",
            password="A-strong-test-password-928!",
        )
        self.writer = User.objects.create_user(
            username="writer_one",
            email="writer@example.com",
        )
        Profile.objects.create(
            user=self.viewer,
            display_name="Reader",
            bio="Reader bio",
        )
        Profile.objects.create(
            user=self.writer,
            display_name="Writer One",
            bio="Writer bio",
        )

    def test_user_search_matches_username_and_display_name(self):
        response = self.client.get(
            reverse("users"),
            {"searched_user": "writer"},
        )

        self.assertContains(response, "Writer One")
        self.assertContains(response, "writer_one")
        self.assertContains(
            response,
            reverse("user_profile", kwargs={"user_id": self.writer.pk}),
        )
        self.assertNotContains(response, "Reader")

    def test_users_page_hides_the_authenticated_user(self):
        self.client.force_login(self.viewer)

        response = self.client.get(reverse("users"))

        self.assertNotContains(response, "Reader")
        self.assertContains(response, "Writer One")

    def test_follow_user_toggles_and_keeps_search_results(self):
        self.client.force_login(self.viewer)
        url = reverse("follow_user", kwargs={"user_id": self.writer.pk})
        next_url = f"{reverse('users')}?searched_user=writer"

        response = self.client.post(url, {"next": next_url})

        self.assertRedirects(response, next_url)
        self.assertTrue(
            Follow.objects.filter(
                follower=self.viewer,
                following=self.writer,
            ).exists()
        )
        self.assertContains(self.client.get(next_url), "Following")

        response = self.client.post(url, {"next": next_url})

        self.assertRedirects(response, next_url)
        self.assertFalse(
            Follow.objects.filter(
                follower=self.viewer,
                following=self.writer,
            ).exists()
        )
        response = self.client.get(next_url)
        self.assertContains(response, "Follow")
        self.assertNotContains(response, "Following")

    def test_user_cannot_follow_themselves(self):
        self.client.force_login(self.viewer)

        response = self.client.post(
            reverse("follow_user", kwargs={"user_id": self.viewer.pk})
        )

        self.assertRedirects(response, reverse("users"))
        self.assertFalse(
            Follow.objects.filter(follower=self.viewer, following=self.viewer).exists()
        )

    def test_user_profile_shows_selected_users_published_posts(self):
        published_post = Post.objects.create(
            title="Writers published post",
            topic="news",
            content="Public content",
            category="technology",
            status="published",
            author=self.writer,
        )
        Post.objects.create(
            title="Writers draft",
            topic="news",
            content="Private draft",
            category="technology",
            status="draft",
            author=self.writer,
        )

        response = self.client.get(
            reverse("user_profile", kwargs={"user_id": self.writer.pk})
        )

        self.assertContains(response, "Writer One")
        self.assertContains(response, published_post.title)
        self.assertNotContains(response, "Writers draft")
        self.assertNotContains(response, "bookmarks")
        self.assertNotContains(response, "Edit profile")
        self.assertNotContains(response, self.writer.email)


class AuthenticationViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="reader",
            email="reader@example.com",
            password="A-strong-test-password-928!",
        )

    def test_login_requires_both_username_and_email(self):
        response = self.client.post(
            reverse("login"),
            {"username": "reader", "password": "A-strong-test-password-928!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

        response = self.client.post(
            reverse("login"),
            {
                "email": "reader@example.com",
                "password": "A-strong-test-password-928!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_accepts_matching_username_and_email(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "reader",
                "email": "reader@example.com",
                "password": "A-strong-test-password-928!",
            },
        )

        self.assertRedirects(response, reverse("create_profile"))

    def test_login_rejects_username_and_email_from_different_users(self):
        get_user_model().objects.create_user(
            username="another",
            email="another@example.com",
            password="Another-test-password-721!",
        )
        response = self.client.post(
            reverse("login"),
            {
                "username": "reader",
                "email": "another@example.com",
                "password": "A-strong-test-password-928!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_clears_session_and_redirects_home(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_registration_shows_form_errors_instead_of_server_error(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "reader",
                "email": "new@example.com",
                "password1": "A-strong-test-password-928!",
                "password2": "A-strong-test-password-928!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")

    def test_registration_then_login_succeeds(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newreader",
                "email": "newreader@example.com",
                "password1": "Another-strong-password-749!",
                "password2": "Another-strong-password-749!",
            },
        )
        self.assertRedirects(response, reverse("login"))

        response = self.client.post(
            reverse("login"),
            {
                "username": "newreader",
                "email": "newreader@example.com",
                "password": "Another-strong-password-749!",
            },
        )
        self.assertRedirects(response, reverse("create_profile"))

    def test_missing_profile_shows_rounded_person_icon(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("home"))

        self.assertContains(response, 'aria-label="Profile icon"')
        self.assertContains(response, "bi bi-person-fill")

    def test_existing_profile_shows_rounded_profile_image(self):
        Profile.objects.create(
            user=self.user,
            display_name="Reader",
            location="Bujumbura, Burundi",
            bio="Test profile",
        )
        self.client.force_login(self.user)

        response = self.client.get(reverse("home"))

        self.assertContains(
            response,
            'src="/media/profile/default-profile.png"',
        )

    def test_profile_page_displays_uploaded_profile_photo(self):
        Profile.objects.create(
            user=self.user,
            display_name="Reader",
            profile_picture="profile/Screenshot_2026-10-29_153224.png",
            location="Bujumbura, Burundi",
            bio="Test profile",
        )
        self.client.force_login(self.user)

        response = self.client.get(reverse("profile"))

        self.assertNotContains(response, "profile-cover")
        self.assertContains(
            response,
            'src="/media/profile/Screenshot_2026-10-29_153224.png"',
        )

    def test_profile_displays_saved_posts_with_bookmark_toggle(self):
        Profile.objects.create(user=self.user, display_name="Reader")
        post = Post.objects.create(
            title="A saved blog post",
            topic="news",
            content="Saved post content",
            category="technology",
            author=self.user,
        )
        Bookmark.objects.create(user=self.user, post=post)
        self.client.force_login(self.user)

        response = self.client.get(reverse("profile"))

        self.assertContains(response, "A saved blog post")
        self.assertContains(response, 'aria-label="Remove bookmark"')
        self.assertContains(response, "bi-bookmark-fill is-bookmark-fill")
        self.assertContains(response, reverse("add_bookmark", args=[post.pk]))

    def test_edit_profile_displays_existing_profile_values(self):
        Profile.objects.create(
            user=self.user,
            display_name="Reader",
            location="Bujumbura, Burundi",
            bio="A short profile bio",
            interests="technology",
        )
        self.client.force_login(self.user)

        response = self.client.get(reverse("edit_profile"))

        self.assertContains(response, 'value="Reader"')
        self.assertContains(response, ">A short profile bio</textarea>")
        self.assertContains(response, 'value="Bujumbura, Burundi" selected')
        self.assertContains(response, 'value="technology" selected')


class PostSlugTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="author")

    def create_post(self, title, slug=""):
        return Post.objects.create(
            title=title,
            slug=slug,
            topic="news",
            content="Post content",
            category="technology",
            author=self.user,
        )

    def test_slug_is_generated_from_title_and_disambiguated(self):
        first_post = self.create_post("A Django Blog Post!")
        second_post = self.create_post("A Django Blog Post!")

        self.assertEqual(first_post.slug, "a-django-blog-post")
        self.assertEqual(second_post.slug, "a-django-blog-post-2")

    def test_generated_slug_fits_field_length(self):
        post = self.create_post("A" * 100)

        self.assertLessEqual(len(post.slug), 50)

    def test_read_more_links_point_to_post_detail_by_slug(self):
        post = self.create_post("A Django Blog Post")
        Post.objects.filter(pk=post.pk).update(
            status="published",
            image="posts/test.jpg",
        )

        response = self.client.get(reverse("posts"))

        detail_url = reverse("post_detail", kwargs={"slug": post.slug})
        self.assertEqual(response.content.decode().count(f'href="{detail_url}"'), 2)

    def test_post_detail_displays_publication_date(self):
        post = self.create_post("A Django Blog Post")
        Post.objects.filter(pk=post.pk).update(image="posts/test.jpg")

        response = self.client.get(
            reverse("post_detail", kwargs={"slug": post.slug})
        )

        expected_date = (
            f"{post.created_at.strftime('%B')} "
            f"{post.created_at.day}, {post.created_at.year}"
        )
        self.assertContains(response, expected_date)

    def test_post_pages_display_like_and_dislike_counts(self):
        post = self.create_post("A Django Blog Post")
        Post.objects.filter(pk=post.pk).update(
            status="published",
            image="posts/test.jpg",
        )
        Like.objects.create(user=self.user, post=post)
        other_user = get_user_model().objects.create_user(username="reactor")
        Dislike.objects.create(user=other_user, post=post)

        list_response = self.client.get(reverse("posts"))
        detail_response = self.client.get(
            reverse("post_detail", kwargs={"slug": post.slug})
        )

        self.assertContains(list_response, "bi-hand-thumbs-up text-white fs-3\">1")
        self.assertContains(list_response, "bi-hand-thumbs-down text-white fs-3\">1")
        self.assertContains(detail_response, 'aria-label="Like post (1)"')
        self.assertContains(detail_response, 'aria-label="Dislike post (1)"')

    def test_like_post_toggles_like_and_count(self):
        post = self.create_post("A Django Blog Post")
        self.client.force_login(self.user)
        url = reverse("like_post", kwargs={"post_id": post.pk})

        like_response = self.client.post(url)

        self.assertEqual(like_response.status_code, 200)
        self.assertEqual(like_response.json(), {"active": True, "count": 1})
        self.assertTrue(Like.objects.filter(user=self.user, post=post).exists())

        unlike_response = self.client.post(url)

        self.assertEqual(unlike_response.status_code, 200)
        self.assertEqual(unlike_response.json(), {"active": False, "count": 0})
        self.assertFalse(Like.objects.filter(user=self.user, post=post).exists())

    def test_dislike_post_toggles_without_changing_users_like(self):
        post = self.create_post("A Django Blog Post")
        Post.objects.filter(pk=post.pk).update(image="posts/test.jpg")
        Like.objects.create(user=self.user, post=post)
        self.client.force_login(self.user)
        url = reverse("dislike_post", kwargs={"post_id": post.pk})

        dislike_response = self.client.post(url)

        self.assertEqual(dislike_response.status_code, 200)
        self.assertEqual(dislike_response.json(), {"active": True, "count": 1})
        self.assertTrue(Like.objects.filter(user=self.user, post=post).exists())
        self.assertTrue(Dislike.objects.filter(user=self.user, post=post).exists())

        undislike_response = self.client.post(url)

        self.assertEqual(undislike_response.status_code, 200)
        self.assertEqual(undislike_response.json(), {"active": False, "count": 0})
        self.assertTrue(Like.objects.filter(user=self.user, post=post).exists())
        self.assertFalse(Dislike.objects.filter(user=self.user, post=post).exists())

    def test_bookmark_post_toggles_bookmark_state(self):
        post = self.create_post("A Django Blog Post")
        self.client.force_login(self.user)
        url = reverse("add_bookmark", kwargs={"post_id": post.pk})

        add_response = self.client.post(url)

        self.assertEqual(add_response.status_code, 200)
        self.assertEqual(add_response.json(), {"bookmarked": True})
        self.assertTrue(Bookmark.objects.filter(user=self.user, post=post).exists())

        remove_response = self.client.post(url)

        self.assertEqual(remove_response.status_code, 200)
        self.assertEqual(remove_response.json(), {"bookmarked": False})
        self.assertFalse(Bookmark.objects.filter(user=self.user, post=post).exists())

    def test_post_detail_bookmark_button_shows_current_state(self):
        post = self.create_post("A Django Blog Post")
        Post.objects.filter(pk=post.pk).update(image="posts/test.jpg")
        self.client.force_login(self.user)
        url = reverse("post_detail", kwargs={"slug": post.slug})

        response = self.client.get(url)

        self.assertContains(response, 'aria-label="Add bookmark"')
        self.assertContains(response, 'aria-pressed="false"')

        Bookmark.objects.create(user=self.user, post=post)
        response = self.client.get(url)

        self.assertContains(response, 'aria-label="Remove bookmark"')
        self.assertContains(response, "bi-bookmark-fill is-bookmark-fill")
        self.assertContains(response, 'aria-pressed="true"')

    def test_bookmark_does_not_toggle_on_get(self):
        post = self.create_post("A Django Blog Post")
        self.client.force_login(self.user)

        response = self.client.get(
            reverse("add_bookmark", kwargs={"post_id": post.pk})
        )

        self.assertEqual(response.status_code, 405)
        self.assertFalse(Bookmark.objects.filter(user=self.user, post=post).exists())


class CreatePostFormTests(TestCase):
    def test_category_options_use_model_values_and_display_labels(self):
        response = self.client.get(reverse("create-post"))

        self.assertContains(
            response,
            '<option value="technology" >Technology</option>',
        )
        self.assertNotContains(response, "---------")

