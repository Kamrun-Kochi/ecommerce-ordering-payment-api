erDiagram

    USERS {
        int id
        string email
        string username
    }

    ORDERS {
        int id
        int user_id
        decimal total_amount
        string status
    }

    ORDER_ITEMS {
        int id
        int order_id
        int product_id
        int quantity
        decimal price
        decimal subtotal
    }

    PRODUCTS {
        int id
        int category_id
        string name
        string sku
        decimal price
        int stock
        string status
    }

    CATEGORIES {
        int id
        string name
        string slug
        int parent_id
    }

    PAYMENTS {
        int id
        int order_id
        string provider
        string transaction_id
        string status
    }

    USERS ||--o{ ORDERS : places

    ORDERS ||--o{ ORDER_ITEMS : contains

    ORDERS ||--o{ PAYMENTS : has

    PRODUCTS ||--o{ ORDER_ITEMS : ordered

    CATEGORIES ||--o{ PRODUCTS : contains

    CATEGORIES ||--o{ CATEGORIES : parent_child