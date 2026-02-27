from app.repositories.additional_route_repo import AdditionalRouteRepo

class logService():
    def __init__(self):
        self.repo = AdditionalRouteRepo()

    def log_service(self, time, message, date):
        AdditionalRouteRepo().add_log(time,  message, date)