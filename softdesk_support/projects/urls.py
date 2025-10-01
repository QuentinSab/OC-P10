from django.urls import path, include
from rest_framework_nested import routers
from projects.views import ProjectViewSet, ContributorViewSet
from issues.views import IssueViewSet, CommentViewSet

router = routers.SimpleRouter()
router.register('projects', ProjectViewSet, basename="project")
router.register('contributors', ContributorViewSet, basename="contributor")

projects_router = routers.NestedSimpleRouter(router, 'projects', lookup='project')
projects_router.register('contributors', ContributorViewSet, basename="project-contributors")
projects_router.register('issues', IssueViewSet, basename="project-issues")

issues_router = routers.NestedSimpleRouter(projects_router, 'issues', lookup='issue')
issues_router.register('comments', CommentViewSet, basename="issue-comments")

urlpatterns = [
    path('', include(router.urls)),
    path('', include(projects_router.urls)),
    path('', include(issues_router.urls)),
]
