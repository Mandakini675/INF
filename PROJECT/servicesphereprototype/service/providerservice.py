from dao.providerdao import ProviderDao
from dao.providerservicedao import ProviderServiceDao
class ProviderService:

    def register_provider(self,provider):
        dao = ProviderDao()

        phone = "".join(provider.phone.split())
        provider.phone = phone

        if provider.name.strip() == "":
            return "Name can not be empty"

        if provider.phone.strip()=="":
            return "Phone can not be emplty"

        existing_provider = dao.get_provider_by_phone(provider.phone)
        if existing_provider:
            return "Provider Already Exists."

        result = dao.add_provider(provider)

        if result:
            return "provider Registered successfully"

        return "Registration Failed"
# ------------------------------->>>
    def find_provider_by_phone(self, phone):
        dao = ProviderDao()
        phone = "".join(phone.split())
       
        if not phone.strip():
            return "Phone cannot be empty."

        provider = dao.get_provider_by_phone(phone)

        if provider is None:
            return "provider not found."

        return provider
    
# ---------------------------->>>
    def add_provider_service(self, provider_id, service_id):

        if not isinstance(provider_id, int) or not isinstance(service_id, int):
            return "IDs must be integers"

        dao = ProviderServiceDao()
        isadded = dao.add_provider_service(provider_id,service_id)

        if isadded:
            return "Service successfully added to provider"
        return "Failed to add service to provider"
# --------------------------->>>
    def get_services_by_provider(self,provider_id):
        
        dao = ProviderServiceDao()
        isthere = dao.get_services_by_provider(provider_id)

        if  not isthere:
            return "NO Services found with this id "

        else:
            return isthere


# --------------------------->>>
    def get_providers_by_service(self, service_id):
        dao = ProviderServiceDao()
        return dao.get_providers_by_service(service_id)

# --------------------------->>>



# --------------------------->>>



# --------------------------->>>