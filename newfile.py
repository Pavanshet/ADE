from abc import ABC,abstractmethod
class parent(ABC):
    @abstractmethod
    def operation(self):
        pass
    @abstractmethod
    def operation1(self):
        pass
class child1(parent):
    def operation(self):
        print("hello0 world")

class child2(child1):
    def operation1(self):
        print("hello world")

obj = child2()
obj.operation1()
