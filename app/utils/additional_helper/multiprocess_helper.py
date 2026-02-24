import math
from functools import lru_cache 

class multiprocessHelper:
    """ This class countes all prime numbers in given range"""

    @classmethod
    def multiprocessing_compute(cls, start, end) -> int:
        count = 0
        for i in range(start, end+1):
            if cls.isPrime(i) : count+=1
        return count


    @staticmethod
    @lru_cache(maxsize=1024)
    def isPrime(num : int) -> bool : 
        if num < 2:  
            return False
        for i in range(2, int(math.sqrt(num)+ 1)):
            if num%i == 0 : return False 
        return True

            