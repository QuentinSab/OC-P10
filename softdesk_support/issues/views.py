from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied

from django_filters.rest_framework import DjangoFilterBackend

from issues.models import Issue, Comment
from projects.models import Project, Contributor

from issues.serializers import IssueSerializer, IssueListSerializer, CommentSerializer, CommentListSerializer

from permissions.permissions import IsAuthorOrReadOnly, IsProjectContributor


class IssueViewSet(viewsets.ModelViewSet):
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly, IsProjectContributor]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["author", "assignee", "priority", "tag", "status"]

    def get_queryset(self):
        user = self.request.user
        project_id = self.kwargs.get("project_pk")
        issues_queryset = Issue.objects.all().select_related("author", "assignee", "project")

        if project_id:
            issues_queryset = issues_queryset.filter(project_id=project_id)

        if user.is_staff:
            return issues_queryset

        return issues_queryset.filter(project__contributors__user=user)

    def perform_create(self, serializer):
        project_id = self.kwargs.get("project_pk") or self.request.data.get("project")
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
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly, IsProjectContributor]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['author', 'issue']

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"

    def get_queryset(self):
        comments_queryset = Comment.objects.all().select_related("author", "issue__project")

        issue_id = self.kwargs.get("issue_pk")
        if issue_id:
            comments_queryset = comments_queryset.filter(issue_id=issue_id)

        return comments_queryset

    def perform_create(self, serializer):
        issue_id = self.kwargs.get("issue_pk") or self.request.data.get("issue")
        issue = Issue.objects.get(id=issue_id)

        # Verify user is contributor
        if not Contributor.objects.filter(user=self.request.user, project=issue.project).exists():
            raise PermissionDenied("Vous n'êtes pas contributeur de ce projet.")

        serializer.save(author=self.request.user, issue=issue)

    def get_serializer_class(self):
        if self.action == "list":
            return CommentListSerializer
        return CommentSerializer
