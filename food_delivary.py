from abc import ABC, abstractmethod
class Order(ABC):
    def __init__(self,customer,items):
        self.customer = customer
        self.items = items

    def food_total(self):
        total = 0
        for item in self.items:
            total += item["price"]
        return total

    @abstractmethod
    def del_charges(self):
        pass

    def total_bill(self):
        return self.food_total() + self.del_charges()
    
class normal(Order):
    def del_charges(self):
        return 40 

class express(Order):
    def del_charges(self):
        return 80

class scheduled(Order):
    def del_charges(self):
        if  super().food_total() >= 500:
            return 0
        else:
            return 30

def calculate_bill(kind,customer,items):
    if kind == "normal":
        c = normal(customer, items)
    elif kind == "express":
        c = express(customer, items)
    elif kind == "scheduled":
        c = scheduled(customer, items)
    return c.total_bill()

print(calculate_bill("express","ananya",items = [
    {"name": "Pizza", "price": 500},
    {"name": "Burger", "price": 400},
    {"name": "Fries", "price": 200}
]))