from rest_framework import serializers
from projects.models import Project, Contributor


class ProjectSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.id")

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


class ProjectListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "id",
            "title",
        ]


class ContributorSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.id")
    project = serializers.ReadOnlyField(source="project.id")

    class Meta:
        model = Contributor
        fields = [
            "id",
            "user",
            "project",
        ]
