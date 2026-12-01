class Booking:
    def __init__(self,cust_id,provider_id,service_id,
        booking_date,start_time,end_time,amount,status= "Pending",
        booking_id = None):

        self.cust_id = cust_id
        self.provider_id = provider_id
        self.service_id = service_id
        self.booking_date = booking_date
        self.start_time = start_time
        self.end_time = end_time
        self.amount = amount
        self.status= status
        self.booking_id = booking_id