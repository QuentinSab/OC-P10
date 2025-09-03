from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied
from django.contrib.auth import get_user_model

from users.serializers import UserSerializer

User = get_user_model()


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer

    def get_queryset(self):
        # Visibility permissions
        user = self.request.user

        if user.is_staff:
            return User.objects.all()

        if user.is_authenticated:
            return User.objects.filter(id=user.id)

        return User.objects.none()

    def get_permissions(self):
        # Allow signup for everyone
        if self.action == "create":
            return [permissions.AllowAny()]

        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        # Age verification before creation
        if serializer.validated_data.get("age", 0) < 15:
            raise PermissionDenied("Vous devez avoir au moins 15 ans.")

        serializer.save()
