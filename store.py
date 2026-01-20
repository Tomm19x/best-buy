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