from fastapi import FastAPI, HTTPException
from app.utils.function_logging import log_function


class GCDRepository:
    # dictanary for string to integer
    string_to_number_dict = {
        'zero' : 0,
        'one' : 1,
        'two' : 2,
        'three' : 3,
        'four' : 4,
        'five' : 5,
        'six' : 6,
        'seven' : 7,
        'eight' : 8,
        'nine' : 9
    }

    #dictanary for integer to string
    number_to_string_dict = {
        integer : string  for string, integer in string_to_number_dict.items()
    }

    # converts input number string to integer
    @classmethod
    @log_function
    def word_to_num(cls, num: str) -> int :
        i = 0
        value = 0
        try : 
            while i < len(num):
                if num[i:i+3] in cls.string_to_number_dict :
                    value = value*10 + cls.string_to_number_dict[num[i:i+3]]
                    i+=3
                elif num[i:i+4] in cls.string_to_number_dict : 
                    value = value*10 + cls.string_to_number_dict[num[i:i+4]]
                    i+=4
                elif num[i:i+5] in cls.string_to_number_dict : 
                    value = value*10 + cls.string_to_number_dict[num[i:i+5]]
                    i+=5
                else : 
                    raise Exception("You entered invalid input.")
        except Exception as e:
            raise HTTPException(status_code=400, detail = "Invalid input !!!")
        return value
    
    # converts integer result to string
    @classmethod
    @log_function
    def num_to_word(cls, num : int) -> str:
        ans = ''
        while num : 
            ans = cls.number_to_string_dict[num%10] + ans
            num//=10
        return ans