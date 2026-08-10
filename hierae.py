class a:
    def s(self):
        print("a class")
class b(a):
    def h(self):
        print("b class")
class c(a):
    def m(self):
        print("c class")
class d(b):
    def l(self):
        print("d class") 
e=d()
e.l() 
                              