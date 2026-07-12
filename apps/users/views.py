from django.shortcuts import render
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.users.serializers import RegisterSerializer

from core.services.user_service import UserService

from rest_framework.exceptions import ValidationError

@extend_schema(
    tags=["Authentication"]
)

class RegisterView(APIView):

    @extend_schema(
        request=RegisterSerializer,
        responses={201: RegisterSerializer}
    )

    def post(self, request):

        try:
            user = UserService.register(
                request.data
            )

            return Response(
                {
                    "message": "Registration successful",
                    "email": user.email,
                },
                status=status.HTTP_201_CREATED,
            )

        except ValidationError as e:

            return Response(
                e.detail,
                status=status.HTTP_400_BAD_REQUEST
            )