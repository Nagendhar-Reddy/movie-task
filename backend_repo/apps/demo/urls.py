from django.urls import path
from .views import PostListView, posts_simple

urlpatterns = [
    path('posts/', PostListView.as_view(), name='post-list'),
    path('posts/simple/', posts_simple, name='posts-simple'),  # For testing
]
