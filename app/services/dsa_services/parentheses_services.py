from fastapi import HTTPException
from app.utils.function_logging import log_function

class ParenthesesGenerator :
    
    @classmethod
    @log_function
    def generate_parentheses(cls, payload) : 
        answer = []
        def generate_all_combinations(opening_brackets : int, closing_brackets : int, current_stack : list[str], n : int):
            nonlocal answer
            if len(current_stack) == 2*n : 
                answer.append( "".join(current_stack))
                return
            
            if opening_brackets > 0 :
                current_stack.append('(')
                generate_all_combinations( opening_brackets-1, closing_brackets, current_stack, n)
                current_stack.pop()

            if opening_brackets < closing_brackets :
                current_stack.append(')')
                generate_all_combinations(opening_brackets, closing_brackets-1, current_stack, n)
                current_stack.pop()
        generate_all_combinations(payload.n, payload.n, [],payload.n)
        return {"combinations" : answer}