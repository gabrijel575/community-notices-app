from django.contrib.auth.forms import UserCreationForm
from community_notices_app.models import User
from django.forms import ModelForm
from .models import Notice


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ("first_name","last_name","email")


class NoticeForm(ModelForm):
    class Meta:
        model = Notice
        fields = ["title","description","category","location","price","images"]