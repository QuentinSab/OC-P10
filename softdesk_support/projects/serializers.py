from rest_framework import serializers
from projects.models import Project, Contributor


class ProjectSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "description",
            "type",
            "author",
            "created_time",
        ]


class ContributorSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")
    project = serializers.ReadOnlyField(source="project.title")

    class Meta:
        model = Contributor
        fields = [
            "id",
            "user",
            "project",
        ]
