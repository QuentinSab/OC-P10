from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Authorize GET, HEAD, and OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True

        # Only author can access others http methods
        return obj.author == request.user
