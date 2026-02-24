import concurrent.futures
import time
from app.utils.additional_helper.message_threading_helper import threadingHelper
from app.utils.function_logging import log_function

class messageThreading():
    """This class generate multiple threads and addends mesage to system.log file"""

    def __init__(self):
        self.helper = threadingHelper()

    @log_function
    def message_threading(self, payload : list[str]):
        start = time.perf_counter()
        no_of_threads = len(payload)

        threads = []
        unique_thread = set()
        with concurrent.futures.ThreadPoolExecutor(max_workers=no_of_threads) as executor:
            for i in range(no_of_threads):
                threads.append(executor.submit(self.helper.write_message,payload[i]))

            for thread in threads:
                unique_thread.add(thread.result())
                
        finish = time.perf_counter()

        return {"no_of_messasge": no_of_threads, "unique_thread_count": len(unique_thread), "execution_time": finish-start}

