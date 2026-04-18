from rest_framework import viewsets, permissions
from django.contrib.auth.models import User
from .models import Post, Comment
from .serializers import  PostSerializer, CommentSerializer, UserSerializer
from .permissions import IsAuthorOrReadOnly



class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [IsAuthorOrReadOnly]


    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return Post.objects.all()
        return Post.objects.filter(is_published=True)
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthorOrReadOnly]

    def get_queryset(self):
        return Comment.objects.filter(post_id=self.kwargs['post_pk'])
    