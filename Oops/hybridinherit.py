class A():
    def __init__(self):
        print("Class A")

class B(A):
    def __init__(self):
        print("class B")
        super().__init__()

class C(B):
    def __init__(self):
        print("class C")
        return super().__init__()

class D(C):
    def __init__(self):
        print("Class D")
        return super().__init__()

obj=D()
