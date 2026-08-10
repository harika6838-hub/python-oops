class h:
    def ha(self):
        print("h class")
class m(h):
    def ma(self):
        print("m class")
class a(m):
    def am(self):
        print("a class")
class s(m):
    def sa(self):
        print("s class")     
p=s()
p.sa()   
p.ha()        