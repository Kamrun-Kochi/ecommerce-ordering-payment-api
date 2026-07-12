from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from core.services.category_service import (
    CategoryService
)
from drf_spectacular.utils import (
    extend_schema
)

@extend_schema(
    tags=["Categories"]
)
class CategoryTreeView(
    APIView
):
    
    def get(
        self,
        request
    ):

        return Response(
            CategoryService
            .get_category_tree()
        )