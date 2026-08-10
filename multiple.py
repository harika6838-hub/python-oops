class si:
    def s(self):
        print("s class")
class mi(si):
    def m(self):
        print("m class")
class hi(mi):
    def h(self):
        print("h class") 

obj=hi()
obj.m()    
obj.s()    
obj.h()