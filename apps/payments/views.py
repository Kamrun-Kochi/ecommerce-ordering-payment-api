from rest_framework.views import APIView
from apps.payments.models import Payment
from rest_framework.permissions import (
    IsAuthenticated
)
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from core.repositories.order_repository import (
    OrderRepository
)

from core.services.payment_service import (
    PaymentService
)

from .serializers import (
    InitiatePaymentSerializer
)

from .serializers import (
    VerifyPaymentSerializer
)

@extend_schema(
    tags=["Payments"]
)
class InitiatePaymentView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]
    @extend_schema(
        request=InitiatePaymentSerializer,
        responses={200: dict}
    )

    def post(
        self,
        request
    ):

        serializer = (
            InitiatePaymentSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        order = (
            OrderRepository.get_user_order(
                serializer.validated_data[
                    "order_id"
                ],
                request.user
            )
        )

        result = (
            PaymentService
            .initiate_payment(
                order,
                serializer.validated_data[
                    "provider"
                ]
            )
        )

        payment = result["payment"]

        return Response({
            "payment_id":
                payment.id,

            "transaction_id":
                payment.transaction_id,

            "status":
                payment.status,

            "client_secret":
                result.get(
                    "client_secret"
                )
        })

@extend_schema(
    tags=["Payments"]
)
class VerifyPaymentView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    @extend_schema(
        request=VerifyPaymentSerializer,
        responses={200: dict}
    )

    def post(
        self,
        request
    ):

        serializer = (
            VerifyPaymentSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        payment = (
            PaymentService
            .verify_payment(
                serializer.validated_data[
                    "transaction_id"
                ]
            )
        )

        return Response({
            "payment_id": payment.id,
            "status": payment.status,
            "order_id": payment.order.id
        })

@extend_schema(
    tags=["Payments"]
)
class UserPaymentsView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    @extend_schema(
        responses={200: dict}
    )
    def get(self, request):

        payments = Payment.objects.filter(
            order__user=request.user
        )

        data = []

        for payment in payments:

            data.append({
                "id": payment.id,
                "provider": payment.provider,
                "transaction_id": payment.transaction_id,
                "status": payment.status,
                "order_id": payment.order.id
            })
        return Response(data)