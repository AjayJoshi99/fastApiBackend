import time
from app.utils.function_logging import log_function
from app.utils.additional_helper.sync_async_helper import syncAsyncHelper

class blockingSimulation:
    """This class simulate blocking simulation"""
    def __init__(self):
        self.helper = syncAsyncHelper()

    @log_function
    def blocking_simulation(self):
        start = time.perf_counter()

        self.helper.blocking_simulation()

        finish = time.perf_counter()

        return  {"message" : f"Task completed successfully in {finish-start} seconds"}