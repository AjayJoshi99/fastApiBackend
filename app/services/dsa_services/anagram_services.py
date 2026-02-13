from app.utils.function_logging import log_function
from app.api.v1.schemas.dsa_schemas import GroupAnagramResponse, GroupAnagramRequest

class GroupAnagram: 

    # This function groups anagrams from the given list of strings and returns a list of lists containing grouped anagrams
    @log_function
    def separate_anagram(self, payload :GroupAnagramRequest) -> GroupAnagramResponse:
        words = payload.words
        mpp = {}

        for word in words:
            sorted_word = "".join(sorted(word))

            if sorted_word in mpp:
                mpp[sorted_word].append(word)
            else:
                mpp[sorted_word] = [word]

        return {"groups": list(mpp.values())}