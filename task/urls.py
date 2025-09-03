from rest_framework.routers import DefaultRouter
from .views import TaskApiViewSet
from django.urls import path, include

router = DefaultRouter()
router.register(r'tasks',TaskApiViewSet)

urlpatterns = [
    path('',include(router.urls))
]
