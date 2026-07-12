from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import IsAdminUserOnly
from apps.products.models import Product
from drf_spectacular.utils import extend_schema
from core.services.category_service import CategoryService
from rest_framework.generics import (
    ListAPIView,
    RetrieveAPIView,
    CreateAPIView,
    UpdateAPIView,
    DestroyAPIView,
)
from rest_framework.permissions import (
    IsAuthenticated
)
from .models import Product
from .serializers import ProductSerializer
from django.shortcuts import get_object_or_404

@extend_schema(
    tags=["Products"]
)

class ProductListView(ListAPIView):

    queryset = Product.objects.filter(
        status="active"
    )

    serializer_class = ProductSerializer

@extend_schema(
    tags=["Products"]
)
class ProductDetailView(RetrieveAPIView):

    queryset = Product.objects.filter(
        status="active"
    )

    serializer_class = ProductSerializer

@extend_schema(
    tags=["Products"]
)
class ProductCreateView(CreateAPIView):
    queryset = Product.objects.all()

    serializer_class = ProductSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdminUserOnly
    ]

@extend_schema(
    tags=["Products"]
)
class ProductUpdateView(UpdateAPIView):
    queryset = Product.objects.all()

    serializer_class = ProductSerializer

    permission_classes = [
        IsAuthenticated,
        IsAdminUserOnly
    ]

@extend_schema(
    tags=["Products"]
)
class ProductDeleteView(DestroyAPIView):
    queryset = Product.objects.all()

    serializer_class = ProductSerializer

    permission_classes = [
        IsAdminUserOnly
    ]

@extend_schema(
    tags=["Products"]
)
class ProductRecommendationView(APIView):

    def get(self, request, product_id):

        product = get_object_or_404(
            Product,
            id=product_id
        )

        products = (
            CategoryService
            .get_related_products(product)
        )

        data = []

        for item in products:

            data.append({
                "id": item.id,
                "name": item.name,
                "price": item.price,
            })

        return Response(data)