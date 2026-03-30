from django.urls import path
from .views import (
    RegisterView,
    ProfileDetailView, ProfileUpdateView,
    LoginView,ProfileListView
)

urlpatterns = [
    path("register",RegisterView.as_view(),name="register"),
    path("profile/<str:username>",ProfileDetailView.as_view(),name="profile"),
    path("profile/update/<int:pk>",ProfileUpdateView.as_view(),name="update"),
    path("login",LoginView.as_view(),name="login"),
    path("lists/",ProfileListView.as_view(),name="lists")
]
