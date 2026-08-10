class address:
    def __init__(self,pin,door,village):
        self.pin=pin
        self.door=door
        self.village=village
class details:
    def f1(self,name,addre):
        self.name=name
        self.addre=addre
        print(self.name)
        print(self.addre.pin,self.addre.door,self.addre.village)
a=address(533291,2,"rangampeta")
d=details()
d.f1("harika",a)

