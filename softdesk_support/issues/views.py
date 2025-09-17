from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied

from issues.models import Issue, Comment
from projects.models import Project, Contributor

from issues.serializers import IssueSerializer

from projects.views import IsAuthorOrReadOnly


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


class IssueViewSet(viewsets.ModelViewSet):
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly, IsProjectContributor]

    def perform_create(self, serializer):
        project_id = self.request.data.get("project")
        project = Project.objects.get(id=project_id)

        # Verify user is contributor
        if not Contributor.objects.filter(user=self.request.user, project=project).exists():
            raise PermissionDenied("Vous n'êtes pas contributeur de ce projet.")

        serializer.save(author=self.request.user, project=project)
