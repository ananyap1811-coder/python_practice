# Calculates water, Electricity and InternetService Bills
from abc import ABC, abstractmethod

class UtilityBill(ABC):
    @abstractmethod
    def calculateBill(self, quantity, rate):
        pass

class ElectricityService(UtilityBill):
    def calculateBill(self, quantity, rate):
        self.quantity = quantity
        self.rate = rate
        return self.quantity * self.rate

class WaterService(UtilityBill):
    def calculateBill(self, quantity, rate):
        self.quantity = quantity
        self.rate = rate
        return self.quantity * self.rate


class InternetService(UtilityBill):
    def calculateBill(self, quantity, rate):
        # Implement this method.
        self.rate = rate
        return rate


def generateUtilityBills(electricityUnits, electricityRate, waterUnits, waterRate, internetFee):
    # Create the required objects and return the result.
    e = ElectricityService()
    w = WaterService()
    i = InternetService()

    total = e.calculateBill(electricityUnits,electricityRate)
    total += w.calculateBill(waterUnits,waterRate)
    total += i.calculateBill(0,internetFee )

    return total

print(generateUtilityBills(0,5,0,3,500))
