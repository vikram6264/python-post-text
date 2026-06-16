import abc as ABC,abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethods
    def receipt(self):
        pass
class child(payment):
    security = "jwt based"
    madeby = "google"

    def pay(self):
        print("use gpay for a pay")   


    def receipt(self):
        print("generate a recipt")     



obj = child()
obj.pay()
obj.receipt()        