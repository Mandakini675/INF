class Service:
    def __init__(self,name,price,duration,active=True,id=None):
        self.name = name
        self.price = price
        self.duration = duration
        self.active = active
        self.id = id
