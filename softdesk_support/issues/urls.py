from django.urls import path, include
from rest_framework.routers import DefaultRouter
from issues.views import IssueViewSet, CommentViewSet

router = DefaultRouter()
router.register('issues', IssueViewSet, basename="issue")
router.register('comments', CommentViewSet, basename="contributor")

urlpatterns = [
    path('', include(router.urls)),
]
