from categories.models import Category


class CategoryRepository:

    @staticmethod
    def get_root_categories():
        return Category.objects.filter(
            parent=None
        )

    @staticmethod
    def get_by_id(category_id):
        return Category.objects.get(
            id=category_id
        )