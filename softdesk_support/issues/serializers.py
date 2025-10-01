from rest_framework import serializers
from users.models import User
from issues.models import Issue, Comment


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.username")
    issue = serializers.ReadOnlyField(source="issue.title")

    class Meta:
        model = Comment
        fields = [
            "uuid",
            "description",
            "author",
            "issue",
            "created_time",
        ]


class CommentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "uuid",
            "author",
        ]


class IssueSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source="author.id")
    assignee = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), allow_null=True)
    project = serializers.ReadOnlyField(source="project.title")
    comments = CommentListSerializer(many=True, read_only=True)

    class Meta:
        model = Issue
        fields = [
            "id",
            "title",
            "description",
            "project",
            "author",
            "assignee",
            "priority",
            "tag",
            "status",
            "created_time",
            "comments",
        ]


class IssueListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Issue
        fields = [
            "id",
            "title",
            "project",
        ]
