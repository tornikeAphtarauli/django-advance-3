from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Post, Comment
from .forms import PostForm, CommentForm
from django.shortcuts import redirect

# Create your views here.

class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    def get_context_data(self, **kwargs):
        response = super().get_context_data(**kwargs)
        response["comment_form"] = CommentForm()
        response["comments"] = self.object.comments.all()
        return response
    def post(self,request,*args,**kwargs):
        post = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid:
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
        return redirect(post.get_absolute_url())
class PostCreateView(LoginRequiredMixin,CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    success_url   = reverse_lazy('blog:post_list')
    def form_valid(self, form):
        form.instance.author == self.request.user
        return super().form_valid(form)
class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    success_url   = reverse_lazy('blog:post_list')
    def test_func(self):
        return self.get_object().author == self.request.user
class PostDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_confirm_delete.html'
    success_url   = reverse_lazy('blog:post_list')
    def test_func(self):
        return self.get_object().author == self.request.user
class CommentDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Comment
    form_class =CommentForm
    template_name = 'blog/comment_confirm_delete.html'
    
    def test_func(self):
        return self.get_object().author == self.request.user
    def get_success_url(self):
        return self.get_object().post.get_absolute_url()
    