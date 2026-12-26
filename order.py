"""One sales order's data and related behavior."""

from pricing import calculate_final_total, classify_order

class SalesOrder:
    """Represent one order, not the whole list of orders."""

    def __init__(self, order_id, unit_price, quantity, discount_pct, tax_pct):
        self.order_id = order_id
        self.unit_price = unit_price
        self.quantity = quantity
        self.discount_pct = discount_pct
        self.tax_pct = tax_pct
        self.total = None
        self.category = None

    def final_total(self):
        # TODO 2: Return the result of calculate_final_total using this
        # object's four numeric attributes. Do not copy the formula here.
        self.total = calculate_final_total(
            self.unit_price, self.quantity, self.discount_pct, self.tax_pct
        )
        return self.total

    def band(self):
        # TODO 3: Return classify_order applied to this object's final total.
        self.category = classify_order(self.total)
        # return self.category


class SpecialOrder(SalesOrder):
    def __init__(self):
        self.category = "special"



if __name__ == "__main__":
    obj = SalesOrder("ORD-001", 50, 4, 10, 3)

    obj2 = SalesOrder("ORD-001", 1000, 5, 10, 3)

    print(obj.final_total())
    print(obj.band())
    print(obj.category)

    # print(obj2.final_total())
    # print(obj2.band())