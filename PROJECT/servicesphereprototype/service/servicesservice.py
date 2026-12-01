from dao.servicedao import ServiceDao

class ServicesService:
    
    def get_all_services(self):
        dao = ServiceDao()
        return dao.get_all_services()
        
       