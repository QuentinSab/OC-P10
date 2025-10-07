from rest_framework import permissions

from issues.models import Issue, Comment
from projects.models import Project, Contributor


class IsSelfOrStaff(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.is_staff or obj == request.user


class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Authorize GET, HEAD, and OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True

        # Only author can access others http methods
        return obj.author == request.user


class IsProjectContributor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):

        if isinstance(obj, Project):
            project = obj
        elif isinstance(obj, Issue):
            project = obj.project
        elif isinstance(obj, Comment):
            project = obj.issue.project
        else:
            return False

        return Contributor.objects.filter(project=project, user=request.user).exists()


class IsContributorSelfOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return obj.user == request.user
