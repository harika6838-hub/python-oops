from  abc import ABC, abstractmethod
class a(ABC):
    def h(self):
        print("h class")
    @abstractmethod    
    def m(self):
        pass          
class c(a):
    def m(self):
        print("abstract class")
s=c()
s.m()
        