from apps.products.models import Product


class ProductRepository:

    @staticmethod
    def get_by_id(product_id):
        return Product.objects.get(id=product_id)

    @staticmethod
    def get_active_products():
        return Product.objects.filter(
            status=Product.Status.ACTIVE
        )

    @staticmethod
    def create(**kwargs):
        return Product.objects.create(**kwargs)

    @staticmethod
    def update(product, **kwargs):

        for key, value in kwargs.items():
            setattr(product, key, value)

        product.save()

        return product

    @staticmethod
    def delete(product):
        product.delete()

    @staticmethod
    def lock_product(product_id):
        return Product.objects.select_for_update().get(
            id=product_id
        )