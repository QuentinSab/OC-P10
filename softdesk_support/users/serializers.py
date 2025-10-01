from rest_framework import serializers
from users.models import User

from projects.models import Contributor
from projects.serializers import ProjectListSerializer


class UserProjectSerializer(serializers.ModelSerializer):
    project = ProjectListSerializer(read_only=True)

    class Meta:
        model = Contributor
        fields = ["project"]


class UserSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    password = serializers.CharField(write_only=True, required=True)
    projects = UserProjectSerializer(source="contributions", many=True, read_only=True)

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)
        instance = super().update(instance, validated_data)
        if password:
            instance.set_password(password)
            instance.save()
        return instance

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "birth_date",
            "age",
            "password",
            "can_be_contacted",
            "can_data_be_shared",
            "projects",
        ]


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username",
        ]
