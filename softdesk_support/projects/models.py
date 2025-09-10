from django.db import models

from users.models import User


class Project(models.Model):
    TYPE_CHOICES = [
        ("BACK-END", "Back-end"),
        ("FRONT-END", "Front-end"),
        ("iOS", "iOS"),
        ("ANDROID", "Android"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="projects")
    created_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Contributor(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="contributions")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="contributors")

    class Meta:
        unique_together = ("user", "project")

    def __str__(self):
        return f"{self.user.username} de {self.project.title}"
