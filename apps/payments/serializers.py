from rest_framework import serializers


class InitiatePaymentSerializer(
    serializers.Serializer
):

    order_id = serializers.IntegerField()

    provider = serializers.ChoiceField(
        choices=[
            "stripe",
            "bkash"
        ]
    )

class VerifyPaymentSerializer(
    serializers.Serializer
):
    transaction_id = serializers.CharField()