graph LR

    PaymentService --> PaymentFactory

    PaymentFactory --> StripeStrategy

    PaymentFactory --> BkashStrategy

    PaymentService --> PaymentRepository

    OrderService --> OrderRepository

    OrderService --> ProductRepository