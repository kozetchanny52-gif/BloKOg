from django.db import migrations, models


def populate_display_names(apps, schema_editor):
    Profile = apps.get_model("post", "Profile")
    database = schema_editor.connection.alias
    for profile in Profile.objects.using(database).filter(display_name__isnull=True).select_related("user"):
        profile.display_name = profile.user.username
        profile.save(using=database, update_fields=["display_name"])


class Migration(migrations.Migration):

    dependencies = [
        ("post", "0003_profile_interests"),
    ]

    operations = [
        migrations.RenameField(
            model_name="profile",
            old_name="image",
            new_name="profile_picture",
        ),
        migrations.AddField(
            model_name="profile",
            name="cover_image",
            field=models.ImageField(
                default="profile/default-profile.png",
                upload_to="profile/",
            ),
        ),
        migrations.AddField(
            model_name="profile",
            name="display_name",
            field=models.CharField(
                max_length=200,
                null=True,
                verbose_name="user_display_name",
            ),
        ),
        migrations.RunPython(
            populate_display_names,
            migrations.RunPython.noop,
        ),
        migrations.AlterField(
            model_name="profile",
            name="display_name",
            field=models.CharField(
                max_length=200,
                unique=True,
                verbose_name="user_display_name",
            ),
        ),
        migrations.AlterField(
            model_name="post",
            name="slug",
            field=models.SlugField(blank=True, unique=True),
        ),
        migrations.AddField(
            model_name="profile",
            name="bio",
            field=models.TextField(default="", max_length=500),
            preserve_default=False,
        ),
    ]
