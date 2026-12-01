class A:
    def __init__(self):
        print("a-----")
class B(A):
    def __init__(self):
        print("b-----")
class c(A):
    def __init__(self):
        print("C-----")
class D(B,A):
    def __init__(self):
        super().__init__()
        print("D-----")
obj = c()
