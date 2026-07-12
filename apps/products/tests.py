from django.test import TestCase

from django.urls import reverse

from rest_framework import status
from rest_framework.test import APITestCase

from apps.users.models import User
from apps.categories.models import Category
from apps.products.models import Product


class TestProductAPI(APITestCase):

    def setUp(self):

        self.admin = User.objects.create_user(
            username="admin",
            email="admin@test.com",
            password="password123",
            is_staff=True
        )

        self.user = User.objects.create_user(
            username="user",
            email="user@test.com",
            password="password123"
        )

        self.category = Category.objects.create(
            name="Electronics"
        )

        self.product = Product.objects.create(
            category=self.category,
            name="Phone",
            sku="PHONE001",
            description="Test phone",
            price=1000,
            stock=10,
            status="active"
        )

    def test_product_list(self):

        response = self.client.get(
            reverse("product-list")
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            len(response.data),
            1
        )

    def test_product_detail(self):

        response = self.client.get(
            reverse(
                "product-detail",
                kwargs={
                    "pk": self.product.id
                }
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["name"],
            self.product.name
        )

    def test_admin_create_product(self):

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.post(
            reverse("product-create"),
            {
                "category": self.category.id,
                "name": "Laptop",
                "sku": "LAPTOP001",
                "description": "Gaming laptop",
                "price": 2000,
                "stock": 5,
                "status": "active"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            Product.objects.count(),
            2
        )

    def test_non_admin_cannot_create_product(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.post(
            reverse("product-create"),
            {
                "category": self.category.id,
                "name": "Laptop",
                "sku": "LAPTOP002",
                "description": "Gaming laptop",
                "price": 2000,
                "stock": 5,
                "status": "active"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_admin_update_product(self):

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.patch(
            reverse(
                "product-update",
                kwargs={
                    "pk": self.product.id
                }
            ),
            {
                "price": 1500
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.product.refresh_from_db()

        self.assertEqual(
            self.product.price,
            1500
        )

    def test_admin_delete_product(self):

        self.client.force_authenticate(
            user=self.admin
        )

        response = self.client.delete(
            reverse(
                "product-delete",
                kwargs={
                    "pk": self.product.id
                }
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertEqual(
            Product.objects.count(),
            0
        )
        
    def test_product_recommendations(self):

        Product.objects.create(
            category=self.category,
            name="Phone 2",
            sku="PHONE002",
            description="Another phone",
            price=1200,
            stock=10
        )

        response = self.client.get(
            f"/api/products/{self.product.id}/recommendations/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            len(response.data),
            1
        )

class ProductModelTest(TestCase):

    def test_product_creation(self):

        category = Category.objects.create(
            name="Electronics"
        )

        product = Product.objects.create(
            category=category,
            name="Phone",
            sku="PHONE123",
            description="Test",
            price=1000,
            stock=10
        )

        self.assertEqual(
            product.name,
            "Phone"
        )