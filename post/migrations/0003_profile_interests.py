from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("post", "0002_post_topic_profile_like"),
    ]

    operations = [
        migrations.AddField(
            model_name="profile",
            name="interests",
            field=models.CharField(
                blank=True,
                choices=[
                    ("technology", "Technology"),
                    ("education", "Education"),
                    ("lifestyle", "Lifestyle"),
                    ("sport", "Sport"),
                    ("entertainment", "Entertainment"),
                ],
                max_length=20,
            ),
        ),
    ]
