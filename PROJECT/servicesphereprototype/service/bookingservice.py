from dao.bookingdao import BookingDao
from datetime import date,time
class BookingService:
    def add_booking(self,booking):
        # 1. Validate IDs
        if not all(isinstance(i, int) and i > 0 for i in [booking.cust_id, booking.provider_id, booking.service_id]):
            return "Invalid IDs"

        # 2. Validate booking date
        if not isinstance(booking.booking_date, date):
            return "Invalid booking date"

        if booking.booking_date < date.today():
            return "Booking date cannot be in the past"

        # 3. Validate time
        if not isinstance(booking.start_time, time) or not isinstance(booking.end_time, time):
            return "Invalid time"

        if booking.start_time >= booking.end_time:
            return "End time must be after start time"

        # 4. Validate amount
        if not isinstance(booking.amount, (int, float)) or booking.amount <= 0:
            return "Invalid amount"

        # 5. Check provider availability
        dao = BookingDao()
        conflicts = dao.check_provider_availability(booking)

        if conflicts:
            return "Provider is already booked during this time"

        # 6. Insert booking
        result = dao.add_booking(booking)

        if result:
            return "Booking successfully created"

        return "Booking failed"
    
    def get_all_bookings(self):
        dao = BookingDao()
        res = dao.get_all_bookings()
        return res
    
    # def check_provider_availability(self, booking):
    #     dao = BookingDao()
    #     res = dao.check_provider_availability(booking)
    #     return res

    def  get_customer_bookings(self,cust_id):
        dao = BookingDao()
        res = dao.get_customer_bookings(cust_id)
        return res
    
    def  get_provider_bookings(self,provider_id):
        dao = BookingDao()
        res = dao.get_provider_bookings(provider_id)
        return res
    
    def get_pending_provider_bookings(self, provider_id):
        dao = BookingDao()
        res = dao.get_pending_provider_bookings(provider_id)
        return res
    
    def update_booking_status(self, booking_id, status):
        dao = BookingDao()
        isupdated = dao.update_booking_status(booking_id,status)

        if isupdated:
            return "Booking status updated successfully."

        return "Unable to update booking status."