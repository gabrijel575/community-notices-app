from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.notices, name='notices'),
    path("login/", auth_views.LoginView.as_view(template_name='community_notices_app/login.html'), name="login"),
    path("register/", views.register, name="register"),
    path("logout/", LogoutView.as_view(), name='logout'),
    path("create_notice/", views.create_notices, name="create_notice"),
    path("my_notices/", views.notices_dashboard, name="my_notices"),
    path("delete_notice/<int:notice_id>/", views.delete_notice, name="delete_notice"),
    path("edit_notice/<int:notice_id>/", views.edit_notice, name="edit_notice"),
]