# E-Commerce Ordering & Payment API

A scalable E-Commerce backend built with Django REST Framework following Service Layer, Repository Pattern, Factory Pattern, and Strategy Pattern architectures.

The project supports product management, category hierarchy, order processing, payment integration, Redis caching, JWT authentication, and API documentation.

---

# Features

## Authentication

- User Registration
- JWT Login
- JWT Refresh Token
- Protected Endpoints

## Products

- Product Listing
- Product Details
- Product Recommendations
- Admin Product Creation
- Admin Product Update
- Admin Product Delete

## Categories

- Hierarchical Categories
- DFS-based Category Tree Traversal
- Redis Caching
- Related Product Recommendations

## Orders

- Create Orders
- Order Item Management
- User Order History
- Stock Validation
- Order Cancellation
- Atomic Transactions

## Payments

- Stripe Integration
- bKash Integration (Mock Sandbox)
- Payment Verification
- Stripe Webhooks
- bKash Webhooks
- Order Completion After Successful Payment

## Architecture

- Service Layer Pattern
- Repository Pattern
- Factory Pattern
- Strategy Pattern
- Dockerized Environment
- Redis Cache
- PostgreSQL Database

## Documentation

- Swagger UI
- OpenAPI Schema

## Testing

- Unit Tests
- API Tests
- Payment Tests
- Order Tests
- Category Tests
- Product Tests
- Authentication Tests

---

# Technology Stack

## Backend

- Python 3.12
- Django
- Django REST Framework

## Database

- PostgreSQL

## Cache

- Redis

## Authentication

- JWT (SimpleJWT)

## Documentation

- DRF Spectacular
- Swagger UI

## Payments

- Stripe
- bKash (Mock Sandbox)

## Deployment

- Docker
- Docker Compose

---

# Project Structure

```text
apps/
├── users
├── products
├── categories
├── orders
└── payments

core/
├── services
├── repositories
├── factories
├── strategies
├── exceptions
└── constants
```

---

# Design Patterns Used

## Service Layer

Business logic is isolated from views.

Example:

```text
OrderService
PaymentService
CategoryService
UserService
```

---

## Repository Pattern

Database access is abstracted away from business logic.

Example:

```text
ProductRepository
OrderRepository
PaymentRepository
```

---

## Factory Pattern

Used for dynamic payment provider selection.

```python
PaymentFactory.get_provider(provider)
```

---

## Strategy Pattern

Each payment provider has its own implementation.

```text
StripeStrategy
BKashStrategy
```

This allows new providers to be added without changing business logic.

---

# Database Schema

## User

- id
- username
- email
- password

## Category

- id
- name
- slug
- parent

## Product

- id
- category
- name
- sku
- description
- price
- stock
- status

## Order

- id
- user
- total_amount
- status

## OrderItem

- id
- order
- product
- quantity
- price
- subtotal

## Payment

- id
- order
- provider
- transaction_id
- status
- raw_response

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/ecommerce-api.git

cd ecommerce-api
```

---

## Create Environment File

Create:

```text
.env
```

Example:

```env
DEBUG=True

SECRET_KEY=your-secret-key

DB_NAME=ecommerce
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432

REDIS_URL=redis://redis:6379/1

STRIPE_SECRET_KEY=your_stripe_secret_key
STRIPE_WEBHOOK_SECRET=your_stripe_webhook_secret
```

---

## Run Docker

```bash
docker-compose up --build
```

---

## Apply Migrations

```bash
docker-compose exec web python manage.py migrate
```

---

## Seed Sample Data

```bash
docker-compose exec web python manage.py seed_data
```

---

# API Documentation

Swagger UI:

```text
http://localhost:8000/api/docs/
```

OpenAPI Schema:

```text
http://localhost:8000/api/schema/
```

---

# Authentication

## Register

```http
POST /api/auth/register/
```

Request:

```json
{
  "username": "testuser",
  "email": "test@test.com",
  "password": "password123"
}
```

---

## Login

```http
POST /api/auth/token/
```

Request:

```json
{
  "email": "test@test.com",
  "password": "password123"
}
```

Response:

```json
{
  "refresh": "...",
  "access": "..."
}
```

---

# Payment Integration

## Stripe

The application integrates with Stripe PaymentIntents.

### Flow

1. Create Order
2. Initiate Payment
3. Create PaymentIntent
4. Store PaymentIntent ID
5. Verify Payment
6. Complete Order

### Important Note

A newly created Stripe PaymentIntent may return:

```text
requires_payment_method
```

until a payment method is attached and confirmed.

In this state the payment remains:

```text
pending
```

This is expected behavior.

### Supported Stripe Status Mapping

| Stripe Status | System Status |
|--------------|--------------|
| succeeded | success |
| requires_payment_method | pending |
| requires_confirmation | pending |
| processing | pending |
| canceled | failed |

### Stripe Webhook Endpoint

```text
/api/payments/webhook/stripe/
```

Supported Events:

- payment_intent.succeeded
- payment_intent.payment_failed

---

## bKash

### Current Implementation

The project implements bKash through Strategy Pattern abstraction.

Supported Features:

- Payment Initiation
- Payment Verification
- Webhook Handling
- Order Completion

### Sandbox Note

Official bKash Sandbox credentials were not available during development.

A mock sandbox strategy was implemented to demonstrate:

- Provider abstraction
- Payment lifecycle
- Order integration
- Webhook support

The implementation can be replaced with official bKash APIs without changing business logic.

### bKash Webhook Endpoint

```text
/api/payments/webhook/bkash/
```

---

# Redis Cache

Redis is used for category tree caching.

Cache Key:

```text
category_tree
```

Cache Duration:

```text
1 hour
```

Start Redis:

```bash
docker-compose up redis
```

---

# Running Tests

Run all tests:

```bash
python manage.py test
```

Run specific app tests:

```bash
python manage.py test apps.orders
```

```bash
python manage.py test apps.products
```

```bash
python manage.py test apps.payments
```

---

# Public Testing Using ngrok

Start Django:

```bash
python manage.py runserver
```

Start ngrok:

```bash
ngrok http 8000
```

Example:

```text
https://repose-festivity-cruncher.ngrok-free.dev
```

Swagger:

```text
https://repose-festivity-cruncher.ngrok-free.dev/api/docs/
```
Note: The ngrok URL is temporary and only available while the local development server is running.

This allows external testing of:

- Authentication
- Products
- Categories
- Orders
- Payments
- Webhooks

---

# Logging

Application logging is enabled for:

- Payment initiation
- Payment verification
- Stripe webhooks
- bKash webhooks
- Cache operations
- Error tracking

---

# Future Improvements

- Official bKash Sandbox Integration
- Async Task Processing with Celery
- Email Notifications
- Payment Retry Mechanism
- Inventory Audit Logs
- CI/CD Pipeline
- Production Deployment

---

# Author

Kamrun Naher

Backend Software Developer

Built as part of an E-Commerce Ordering & Payment API assessment project.