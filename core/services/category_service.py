from django.core.cache import cache
import logging
from apps.categories.models import Category
from apps.products.models import Product

from core.constants import (
    CATEGORY_TREE_CACHE_KEY,
    CACHE_TIMEOUT,
)

logger = logging.getLogger(__name__)
class CategoryService:

    @staticmethod
    def dfs(node, result):

        result.append({
            "id": node.id,
            "name": node.name,
        })

        for child in node.children.all():

            CategoryService.dfs(
                child,
                result
            )

    @staticmethod
    def get_category_tree():

        try:
            cached_tree = cache.get(
                CATEGORY_TREE_CACHE_KEY
            )
        except Exception as e:
            logger.warning(
                f"Cache unavailable: {e}"
            )
            cached_tree = None

        if cached_tree:
            return cached_tree

        result = []

        roots = Category.objects.filter(
            parent=None
        )

        for root in roots:

            CategoryService.dfs(
                root,
                result
            )

        try:
            cache.set(
                CATEGORY_TREE_CACHE_KEY,
                result,
                CACHE_TIMEOUT
            )
        except Exception as e:
            logger.warning(
                f"Cache unavailable: {e}"
            )

        return result

    @staticmethod
    def get_category_ids(
        node,
        result
    ):

        result.append(node.id)

        for child in node.children.all():

            CategoryService.get_category_ids(
                child,
                result
            )

    @staticmethod
    def get_related_products(
        product
    ):

        category_ids = []

        CategoryService.get_category_ids(
            product.category,
            category_ids
        )

        return Product.objects.filter(
            category_id__in=category_ids
        ).exclude(
            id=product.id
        )[:5]