from rest_framework import serializers
from projects.models import Project, Contributor

from issues.serializers import IssueListSerializer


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


class ContributorListSerializer(serializers.ModelSerializer):
    user_id = serializers.ReadOnlyField(source="user.id")
    username = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Contributor
        fields = [
            "user_id",
            "username",
        ]


class ProjectSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.id")
    contributors = ContributorListSerializer(many=True, read_only=True)
    issues = IssueListSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "description",
            "type",
            "author",
            "created_time",
            "contributors",
            "issues",
        ]


class ProjectListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "id",
            "title",
        ]
