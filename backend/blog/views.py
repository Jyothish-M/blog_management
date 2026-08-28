from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer, UserSerializer
from .permissions import IsOwnerOrReadOnly, IsAdminUser, IsOwnerOrAdmin
from django.contrib.auth.models import User


class UserViewSet(viewsets.ModelViewSet):
    """
    Access rules:
    - list / retrieve  → admin only
    - create           → admin only
    - update / delete  → admin only
    - /users/me/       → any authenticated user
    """
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        """Any authenticated user can fetch their own profile."""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class PostViewSet(viewsets.ModelViewSet):
    """
    Access rules:
    - list / retrieve  → any authenticated user
    - create           → any authenticated user
    - update / delete  → owner only (or admin)
    """
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticated()]
        if self.action == 'create':
            return [permissions.IsAuthenticated()]
        # update / partial_update / destroy
        return [permissions.IsAuthenticated(), IsOwnerOrAdmin()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """
    Access rules:
    - list / retrieve  → any authenticated user
    - create           → any authenticated user
    - update / delete  → comment owner only (or admin)
    """
    queryset = Comment.objects.all().order_by('-created_at')
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticated()]
        if self.action == 'create':
            return [permissions.IsAuthenticated()]
        return [permissions.IsAuthenticated(), IsOwnerOrAdmin()]

    def perform_create(self, serializer):
        post_id = self.request.data.get('post_id') or self.kwargs.get('post_pk')
        if post_id:
            try:
                post = Post.objects.get(id=post_id)
                serializer.save(author=self.request.user, post=post)
            except Post.DoesNotExist:
                pass
        else:
            serializer.save(author=self.request.user)
