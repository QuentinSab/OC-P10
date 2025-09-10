from django.contrib import admin

from projects.models import Project, Contributor


class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "type")


class ContributorAdmin(admin.ModelAdmin):
    list_display = ("user", "project")


admin.site.register(Project, ProjectAdmin)
admin.site.register(Contributor, ContributorAdmin)
