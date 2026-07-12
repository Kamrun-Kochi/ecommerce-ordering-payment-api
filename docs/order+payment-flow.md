graph TD

    User[User]

    User --> CreateOrder[Create Order]

    CreateOrder --> OrderService

    OrderService --> LockProduct[select_for_update()]

    LockProduct --> StockCheck{Stock Available?}

    StockCheck -- No --> Reject[OutOfStockException]

    StockCheck -- Yes --> OrderCreated[Order Created]

    OrderCreated --> InitiatePayment

    InitiatePayment --> PaymentService

    PaymentService --> PaymentFactory

    PaymentFactory --> StripeStrategy

    PaymentFactory --> BkashStrategy

    StripeStrategy --> Stripe

    BkashStrategy --> Bkash

    Stripe --> VerifyPayment

    Bkash --> VerifyPayment

    VerifyPayment --> Success{Success?}

    Success -- No --> CancelOrder

    Success -- Yes --> CompleteOrder

    CompleteOrder --> ReduceStock

    ReduceStock --> MarkPaid[Order Status = PAID]

    CancelOrder --> MarkCancelled[Order Status = CANCELLED]