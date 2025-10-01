from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied
from users.models import User

from users.serializers import UserSerializer, UserListSerializer
from permissions.permissions import IsSelfOrStaff


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer

    def get_queryset(self):
        # Visibility permissions
        user = self.request.user

        users_queryset = User.objects.all().prefetch_related("contributions__project")

        if user.is_staff:
            return users_queryset
        if user.is_authenticated:
            return users_queryset.filter(id=user.id)

        return User.objects.none()

    def get_permissions(self):
        # Allow signup for everyone
        if self.action == "create":
            return [permissions.AllowAny()]

        return [permissions.IsAuthenticated(), IsSelfOrStaff()]

    def perform_create(self, serializer):
        # Age verification before creation
        user = User(**serializer.validated_data)

        if user.age() is not None and user.age() < 15:
            raise PermissionDenied("Vous devez avoir au moins 15 ans.")

        serializer.save()

    def get_serializer_class(self):
        if self.action == "list":
            return UserListSerializer

        return UserSerializer
