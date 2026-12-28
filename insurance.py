from abc import ABC, abstractmethod
import math
class Insurance(ABC):
    @abstractmethod
    def calculatePremium(self, amount):
        pass
    @abstractmethod
    def calculateCoverage(self, amount):
        pass

class HealthInsurance(Insurance):
    def calculatePremium(self, amount):
        return math.floor(amount * (5/100))
    def calculateCoverage(self, amount):
        return math.floor(amount*(80/100))

class VehicleInsurance(Insurance):
    def calculatePremium(self, amount):
        return math.floor(amount * (3/100))
    def calculateCoverage(self, amount):
        # Implement this method.
        return math.floor(amount * (60/100))

def calculateInsurancePremiums(healthAmount, vehicleAmount):
    # Create the required objects and return the result.
    h = HealthInsurance()
    v = VehicleInsurance()
    
    result = []
    result.append(h.calculatePremium(healthAmount))
    result.append(h.calculateCoverage(healthAmount))
    result.append(v.calculatePremium(vehicleAmount))
    result.append(v.calculateCoverage(vehicleAmount))
    return result

print(calculateInsurancePremiums(0,5000))

    