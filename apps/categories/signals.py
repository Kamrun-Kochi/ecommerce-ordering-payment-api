from django.db.models.signals import (
    post_save,
    post_delete
)

from django.dispatch import receiver

from django.core.cache import cache

from apps.categories.models import Category

from core.constants import (
    CATEGORY_TREE_CACHE_KEY
)


@receiver(post_save, sender=Category)
@receiver(post_delete, sender=Category)
def clear_category_cache(
    sender,
    **kwargs
):
    cache.delete(
        CATEGORY_TREE_CACHE_KEY
    )