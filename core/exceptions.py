class OutOfStockException(Exception):
    """Raised when requested quantity exceeds available stock."""
    pass


class PaymentFailedException(Exception):
    """Raised when payment verification fails."""
    pass


class UnsupportedProviderException(Exception):
    """Raised when an unsupported payment provider is requested."""
    pass


class OrderNotFoundException(Exception):
    """Raised when order cannot be found."""
    pass


class ProductNotFoundException(Exception):
    """Raised when product cannot be found."""
    pass