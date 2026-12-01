class Provider:
    def __init__(self,name,phone,active=True,provider_id = None):
        self.provider_id = provider_id
        self.name = name
        self.phone = phone
        self.active = active