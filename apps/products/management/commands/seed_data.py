from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

from apps.categories.models import Category
from apps.products.models import Product

User = get_user_model()


class Command(BaseCommand):
    help = "Seed sample ecommerce data"

    def handle(self, *args, **kwargs):

        admin, created = User.objects.get_or_create(
            email="admin@example.com",
            defaults={
                "username": "admin",
                "is_staff": True,
                "is_superuser": True,
            }
        )

        if created:
            admin.set_password("admin123")
            admin.save()

        electronics, _ = Category.objects.get_or_create(
            name="Electronics",
            slug="electronics"
        )

        mobile, _ = Category.objects.get_or_create(
            name="Mobile",
            slug="mobile",
            parent=electronics
        )

        Product.objects.get_or_create(
            sku="S24-001",
            defaults={
                "name": "Samsung S24",
                "description": "Sample phone",
                "price": 1000,
                "stock": 20,
                "category": mobile,
            }
        )

        Product.objects.get_or_create(
            sku="IP15-001",
            defaults={
                "name": "iPhone 15",
                "description": "Sample iPhone",
                "price": 1200,
                "stock": 15,
                "category": mobile,
            }
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Sample data seeded successfully."
            )
        )