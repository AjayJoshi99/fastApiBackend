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

        for i in range(5):
            self.helper.blocking_simulation()

        finish = time.perf_counter()

        return  {"message" : f"5 Task ( 5 seconds each ) completed successfully in {finish-start} seconds"}