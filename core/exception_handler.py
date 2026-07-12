from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import exception_handler
from core.exceptions import (
    OutOfStockException,
    UnsupportedProviderException,
)


def custom_exception_handler(
    exc,
    context
):
    response = exception_handler(exc, context)

    if isinstance(exc, OutOfStockException):
        return Response(
            {"error": str(exc)},
            status=status.HTTP_400_BAD_REQUEST
        )

    if isinstance(
        exc,
        UnsupportedProviderException
    ):
        return Response(
            {"error": str(exc)},
            status=status.HTTP_400_BAD_REQUEST
        )

    return response