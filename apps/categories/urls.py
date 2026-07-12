from django.urls import path, include
from .views import CategoryTreeView

urlpatterns = [
    path(
        "tree/",
        CategoryTreeView.as_view(),
        name="category-tree",
    ),
]