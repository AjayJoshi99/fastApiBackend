import time
import os
import concurrent.futures
from app.utils.additional_helper.multiprocess_helper import multiprocessHelper
from app.api.v1.schemas.additional_schemas import MultiprocessResponse
from app.utils.function_logging import log_function

class computeMultiprocessing:
    """ This class creates multiple process and computes no. of primes in chunck"""
    
    def __init__(self):
        self.helper = multiprocessHelper()

    @log_function
    def compute_processing(self, limit : int) -> MultiprocessResponse:
        start = time.perf_counter()
        no_of_process = os.cpu_count()-1
        chunk = limit//no_of_process
        
        processes = []
        total_primes = 0
        with concurrent.futures.ProcessPoolExecutor() as executor: 
            for i in range(no_of_process):
                if i != no_of_process-1:
                    processes.append(executor.submit(self.helper.multiprocessing_compute, chunk*i + 1, chunk*(i+1)))
                else :
                    processes.append(executor.submit(self.helper.multiprocessing_compute, chunk*i+1, limit))

            for process in processes:
                total_primes += process.result()
    
        return {"total_prime" : total_primes, "process_used" : no_of_process, "execution_time": time.perf_counter()-start}