from abc import ABC, abstractmethod 


class Reports(ABC):

    @abstractmethod
    def financial_summary(self):
        pass


    @abstractmethod
    def expense_analysis(self):
        pass
