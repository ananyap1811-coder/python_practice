from abc import ABC, abstractmethod

class PrintingService(ABC):
    @abstractmethod
    def calculateCost(self, pages, rate):
        pass

class BlackAndWhitePrinting(PrintingService):
    def calculateCost(self, pages, rate):
        # Implement this method.
        self.pages = pages
        self.rate = rate
        return self.pages * self.rate


def calculateOfficePrintingCost(pages, rate):
    # Create the required objects and return the result.
    p = BlackAndWhitePrinting()
    return p.calculateCost(pages,rate)

print(calculateOfficePrintingCost(27,10))