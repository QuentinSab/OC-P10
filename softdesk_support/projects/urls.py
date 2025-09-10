from django.urls import path, include
from rest_framework.routers import DefaultRouter
from projects.views import ProjectViewSet, ContributorViewSet

router = DefaultRouter()
router.register('projects', ProjectViewSet, basename="project")
router.register('contributors', ContributorViewSet, basename="contributor")

urlpatterns = [
    path('', include(router.urls)),
]
