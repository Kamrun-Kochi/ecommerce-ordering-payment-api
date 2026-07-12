from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from core.services.order_service import (
    OrderService
)

from rest_framework import status

from .serializers import (
    CreateOrderSerializer
)

@extend_schema(
    tags=["Orders"]
)
class CreateOrderView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]
    @extend_schema(
        request=CreateOrderSerializer
    )
    def post(
        self,
        request
    ):

        serializer = (
            CreateOrderSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        order = (
            OrderService.create_order(
                request.user,
                serializer.validated_data[
                    "items"
                ]
            )
        )

        return Response({
            "order_id":
                order.id,

            "total_amount":
                order.total_amount,

            "status":
                order.status
        },
        status=status.HTTP_201_CREATED
        )

@extend_schema(
    tags=["Orders"]
)
class UserOrdersView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        orders = (
            request.user.orders.all()
        )

        data = []

        for order in orders:

            data.append({
                "id": order.id,
                "total_amount":
                    order.total_amount,
                "status":
                    order.status
            })

        return Response(data)