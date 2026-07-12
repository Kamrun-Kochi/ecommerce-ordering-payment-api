from django.test import TestCase
from django.core.cache import cache
from rest_framework.test import APITestCase
from rest_framework import status
from apps.products.models import Product
from apps.categories.models import Category
from core.constants import CATEGORY_TREE_CACHE_KEY
from core.services.category_service import (
    CategoryService
)


class TestCategoryService(
    TestCase
):

    def test_category_tree_dfs(self):

        root = Category.objects.create(
            name="Electronics"
        )

        Category.objects.create(
            name="Phones",
            parent=root
        )

        tree = (
            CategoryService
            .get_category_tree()
        )

        self.assertEqual(
            len(tree),
            2
        )

    from core.constants import CATEGORY_TREE_CACHE_KEY

    def test_category_tree_cache(self):

        cache.clear()

        root = Category.objects.create(
            name="Electronics"
        )
        Category.objects.create(
            name="Phones",
            parent=root
        )
        CategoryService.get_category_tree()
        print(
            cache.get(CATEGORY_TREE_CACHE_KEY)
        )

        cached = cache.get(
            CATEGORY_TREE_CACHE_KEY
        )

        self.assertIsNotNone(cached)


class TestCategoryAPI(APITestCase):

    def test_category_tree_api(self):

        root = Category.objects.create(
            name="Electronics"
        )

        Category.objects.create(
            name="Phones",
            parent=root
        )

        response = self.client.get(
            "/api/categories/tree/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_related_products(self):

        root = Category.objects.create(
            name="Electronics"
        )

        phones = Category.objects.create(
            name="Phones",
            parent=root
        )

        p1 = Product.objects.create(
            category=phones,
            name="Phone A",
            sku="PA",
            description="A",
            price=100,
            stock=10
        )

        Product.objects.create(
            category=phones,
            name="Phone B",
            sku="PB",
            description="B",
            price=200,
            stock=10
        )

        related = (
            CategoryService
            .get_related_products(p1)
        )

        self.assertEqual(
            related.count(),
            1
        )