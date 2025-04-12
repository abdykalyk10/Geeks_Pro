from django.urls import path
from tasks.views import TaskListCreateAPIView, TaskDetailAPIView

urlpatterns = [
    path('api/v1/tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),
    path('api/v1/tasks/<int:pk>/', TaskDetailAPIView.as_view(), name='task-detail'),
]

from tasks import views