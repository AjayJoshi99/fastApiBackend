import time
import asyncio
from app.utils.function_logging import log_function
from app.utils.additional_helper.sync_async_helper import syncAsyncHelper

class nonblockingSimulation:
    """This class just wait for 5 seconds for tasks"""
    def __init__(self):
        self.helper = syncAsyncHelper()

    @log_function
    async def nonblocking_simulation(self):
        start = time.perf_counter()
        tasks = [self.helper.non_blocking_simulation() for i in range(5) ]
        await asyncio.gather(*tasks)
        finish = time.perf_counter()

        return  {"message" : f"5 Task ( 5 seconds each )  completed successfully in {finish-start} seconds"}