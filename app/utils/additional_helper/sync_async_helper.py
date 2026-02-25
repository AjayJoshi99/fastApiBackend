import time
import asyncio

class syncAsyncHelper:
    """ This class provide async and sunc functions """

    def blocking_simulation(self):
        time.sleep(5)

    async def non_blocking_simulation(self):
         await asyncio.sleep(5)