graph TD

    Client[Client / Postman]

    Client --> JWT[JWT Authentication]

    JWT --> API[Django REST API]

    API --> Views[DRF Views]

    Views --> Service[Service Layer]

    Service --> Repo[Repository Layer]

    Repo --> ORM[Django ORM]

    ORM --> DB[(PostgreSQL)]

    Service --> Cache[(Redis Cache)]

    Service --> Factory[PaymentFactory]

    Factory --> Stripe[StripeStrategy]

    Factory --> Bkash[BkashStrategy]

    Stripe --> StripeAPI[Stripe API]

    StripeAPI --> Webhook[Stripe Webhook]

    Webhook --> Service

    Bkash --> BkashWebhook[bKash Webhook]

    BkashWebhook --> Service