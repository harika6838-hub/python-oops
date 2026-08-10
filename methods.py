class h:
    c=1
    @staticmethod
    def st(x,y):
        print(x,y)
    @classmethod
    def cl(cls):
        print(cls.c)
    def ins(self,a):
        self.a=a
        print(self.a)
p=h()
p.st(10,20)
p.cl()
p.ins(30)                