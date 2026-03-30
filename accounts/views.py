from django.shortcuts import render,get_object_or_404
from django.views.generic import CreateView, UpdateView, DetailView,ListView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.urls import reverse_lazy
from .forms import RegisterForm, LoginForm, ProfileForm
from .models import Profile
from django.core.mail import send_mail

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "register.html"
    success_url = reverse_lazy("blog:post_list")
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response
    
class ProfileDetailView(DetailView):
    model = User
    template_name = "detail.html"
    context_object_name = "profile_user"
    slug_field = "username"
    slug_url_kwarg = "username"
    def get_context_data(self, **kwargs):
        response = super().get_context_data(**kwargs)
        response["posts"] = Profile.objects.post_set.all()
        return response
    
class ProfileUpdateView(LoginRequiredMixin,UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = "update.html"
    
    
    
    def get_object(self, queryset = ...):
        profile, _ = Profile.objects.get_or_create(user = self.request.user)
        return profile
    def form_valid(self, form):
        response = super().form_valid(form)
        if self.request.user.email:
              send_mail(
                subject="Profile Updated",
                message=f"Hello {self.request.user.username}, your profile has been updated successfully.",
                from_email=None, 
                recipient_list=[self.request.user.email],
                fail_silently=False,
            )
        return response
    def get_success_url(self):
        return reverse_lazy("profile",kwargs ={"username":self.request.user.username})
    
class LoginView(LoginView):
    template_name = "login.html"
    authentication_form = LoginForm
    def get_success_url(self):
        return reverse_lazy("profile", kwargs ={"username":self.request.user.username})
class ProfileListView(ListView):
    model = User
    template_name = "lists.html"
    context_object_name = "users"
