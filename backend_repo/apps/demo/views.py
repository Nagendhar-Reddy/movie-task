from rest_framework import generics, pagination, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.db.models import Prefetch
from .models import Post, Comment
from .serializers import PostSerializer


class PostPagination(pagination.PageNumberPagination):
    page_size = 5  # Smaller page size for easier testing
    page_size_query_param = 'page_size'
    max_page_size = 50
    
    def get_paginated_response(self, data):
        return Response({
            'links': {
                'next': self.get_next_link(),
                'previous': self.get_previous_link(),
            },
            'count': self.page.paginator.count,
            'total_pages': self.page.paginator.num_pages,
            'current_page': self.page.number,
            'page_size': self.page_size,
            'results': data
        })


class PostListView(generics.ListAPIView):
    """
    API endpoint for infinite scrolling list of posts with comments.
    
    GET /api/posts/
    GET /api/posts/?page=2
    GET /api/posts/?page_size=3
    GET /api/posts/?page=2&page_size=3
    """
    serializer_class = PostSerializer
    pagination_class = PostPagination
    
    def get_queryset(self):
        return Post.objects.select_related('user').prefetch_related(
            'comments__user'
        ).order_by('-timestamp')


# Alternative simple function-based view for testing
@api_view(['GET'])
def posts_simple(request):
    """Simple view to test if basic functionality works"""
    posts = Post.objects.select_related('user').order_by('-timestamp')[:10]
    serializer = PostSerializer(posts, many=True)
    return Response({
        'count': posts.count(),
        'results': serializer.data
    })
