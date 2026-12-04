from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.forms import ModelForm
from django.contrib.auth.models import User
from post.models import Profile,Post

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email
class Profile(ModelForm):
    class Meta:
        model=Profile
        fields=("display_name","profile_picture","location","bio","interests")
class PostForm(ModelForm):
    class Meta:
        model = Post
        fields = ("title", "topic", "content", "image", "category")