from typing import List, Tuple
from products import Product

class Store:
    def __init__(self, products: List[Product]):
        if not isinstance(products, list):
            raise TypeError("products must be a list of Product instances")

        if not all(isinstance(p, Product) for p in products):
            raise TypeError("products must contain only Product instances")

        self.products = products

    def add_product(self, product: Product):
        self.products.append(product)

    def remove_product(self, product: Product):
        if product in self.products:
            self.products.remove(product)

    def get_total_quantity(self) -> int:
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> List[Product]:
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list: List[Tuple[Product, int]]) -> float:
        total_price = 0.0
        for product, quantity in shopping_list:
            total_price += product.buy(quantity)
        return total_price