from django.urls import path, include
from rest_framework.routers import DefaultRouter
from issues.views import IssueViewSet

router = DefaultRouter()
router.register('projects', IssueViewSet, basename="issue")

urlpatterns = [
    path('', include(router.urls)),
]
