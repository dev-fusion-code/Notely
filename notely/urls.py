from django.urls import path
from . import views

app_name = "notely"

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile, name="profile"),
    path("", views.index, name="index"),
    path("notes/<uuid:note_id>/", views.note_detail, name="note_detail"),
    path("notes/create/", views.create_note, name="create_note"),
    path("notes/<uuid:note_id>/delete/", views.delete_note, name="delete_note"),
    path("toggle-theme/", views.toggle_theme, name="toggle_theme"),
]