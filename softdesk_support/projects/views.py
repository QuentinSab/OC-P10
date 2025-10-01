from rest_framework import viewsets, permissions
from projects.models import Project, Contributor

from django_filters.rest_framework import DjangoFilterBackend

from projects.serializers import ProjectSerializer, ProjectListSerializer, ContributorSerializer
from permissions.permissions import IsAuthorOrReadOnly


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated, IsAuthorOrReadOnly]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['type', 'author']

    def get_queryset(self):
        return Project.objects.all().prefetch_related("contributors__user").select_related("author")

    def perform_create(self, serializer):
        project = serializer.save(author=self.request.user)
        Contributor.objects.create(user=self.request.user, project=project)

    def get_serializer_class(self):
        if self.action == "list":
            return ProjectListSerializer
        return ProjectSerializer


class ContributorViewSet(viewsets.ModelViewSet):
    serializer_class = ContributorSerializer
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['project', 'user']

    def get_queryset(self):
        contributors_queryset = Contributor.objects.all().select_related("user", "project")
        project_id = self.kwargs.get("project_pk")

        if project_id:
            contributors_queryset = contributors_queryset.filter(project_id=project_id)

        return contributors_queryset

    def perform_create(self, serializer):
        project = Project.objects.get(id=self.kwargs["project_pk"])
        serializer.save(user=self.request.user, project=project)
