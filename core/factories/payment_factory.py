from core.strategies.stripe_strategy import (
    StripeStrategy
)

from core.strategies.bkash_strategy import (
    BKashStrategy
)

from core.exceptions import (
    UnsupportedProviderException
)

class PaymentFactory:

    @staticmethod
    def get_provider(
        provider
    ):

        providers = {

            "stripe":
                StripeStrategy(),

            "bkash":
                BKashStrategy(),
        }

        if provider not in providers:

            raise UnsupportedProviderException(
                f"Unsupported payment provider: {provider}"
            )

        return providers[
            provider
        ]