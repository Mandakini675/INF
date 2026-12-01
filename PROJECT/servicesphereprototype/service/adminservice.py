from dao.admindao import AdminDao

class AdminService:

    def get_platform_counts(self):
        dao = AdminDao()
        result = dao.get_platform_counts()

        if result is None:
            return None

        return {
            "total_customers": result[0],
            "total_providers": result[1],
            "total_services": result[2],
            "total_bookings": result[3]
        }
    def get_booking_status_counts(self):
        dao = AdminDao()
        result = dao.get_booking_status_counts()

        if result is None:
            return None

        status_counts = {
            "Pending": 0,
            "Confirmed": 0,
            "Rejected": 0
        }

        for status, count in result:
            if status in status_counts:
                status_counts[status] = count

        return status_counts