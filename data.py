class Address:
    def __init__(self,city,door):
        self.city=city
        self.door=door
class Details:
    def __init__(self,name,add):
        self.name=name
        self.add=add
    def dis(self):
        print(self.name)
        print(self.add.city,self.add.door)  
a=Address("rangampeta",2-34)
d=Details("harika",a)                  
d.dis()

