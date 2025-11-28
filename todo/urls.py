from django.urls import path
from .views import TodoView

urlpatterns = [
    path("todo/", TodoView.as_view({'get': 'list', 'post': 'create'})),
    path("todo/<int:pk>/", TodoView.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}))
]
