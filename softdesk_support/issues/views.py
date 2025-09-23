from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied

from django_filters.rest_framework import DjangoFilterBackend

from issues.models import Issue, Comment
from projects.models import Project, Contributor

from issues.serializers import IssueSerializer, IssueListSerializer, CommentSerializer, CommentListSerializer

from permissions.permissions import IsAuthorOrReadOnly, IsProjectContributor


class IssueViewSet(viewsets.ModelViewSet):
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly, IsProjectContributor]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['project', 'author', 'assignee', 'priority', 'tag', 'status']

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Issue.objects.all()

        # Return only issues where user is contributor
        return Issue.objects.filter(project__contributors__user=user)

    def perform_create(self, serializer):
        project_id = self.request.data.get("project")
        project = Project.objects.get(id=project_id)

        # Verify user is contributor
        if not Contributor.objects.filter(user=self.request.user, project=project).exists():
            raise PermissionDenied("Vous n'êtes pas contributeur de ce projet.")

        # Verify assignee is contributor (if defined)
        assignee = serializer.validated_data.get("assignee")
        if assignee and not Contributor.objects.filter(user=assignee, project=project).exists():
            raise PermissionDenied("L'utilisateur assigné doit être contributeur du projet.")

        serializer.save(author=self.request.user, project=project)

    def get_serializer_class(self):
        if self.action == "list":
            return IssueListSerializer
        return IssueSerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly, IsProjectContributor]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['author', 'issue']

    def perform_create(self, serializer):
        issue_id = self.request.data.get("issue")
        issue = Issue.objects.get(id=issue_id)

        # Verify user is contributor
        if not Contributor.objects.filter(user=self.request.user, project=issue.project).exists():
            raise PermissionDenied("Vous n'êtes pas contributeur de ce projet.")

        serializer.save(author=self.request.user, issue=issue)

    def get_serializer_class(self):
        if self.action == "list":
            return CommentListSerializer
        return CommentSerializer
