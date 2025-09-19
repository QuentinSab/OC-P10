from django.contrib import admin

from issues.models import Issue, Comment


class IssueAdmin(admin.ModelAdmin):
    list_display = ("title", "id", "project", "author")


class CommentAdmin(admin.ModelAdmin):
    list_display = ("uuid", "issue", "author")


admin.site.register(Issue, IssueAdmin)
admin.site.register(Comment, CommentAdmin)
