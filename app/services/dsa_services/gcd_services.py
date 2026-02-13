from app.utils.dsa_helpers.gcd_helpers import GCDRepository 
from app.utils.function_logging import log_function

class GCDServices:
    def __init__(self):
        self.repo = GCDRepository()

    @log_function
    def compute(self, payload):
        num1 = self.repo.word_to_num(payload.num1)
        num2 = self.repo.word_to_num(payload.num2)
        result = self._gcd_function(num1, num2)
        return {"result": self.repo.num_to_word(result)}
    
    @log_function
    def _gcd_function(self, a : int, b : int) ->int : 
        return self._gcd(a, b)

    def _gcd(self, a: int, b: int) -> int:
        if b == 0:
            return a
        return self._gcd(b, a % b)
