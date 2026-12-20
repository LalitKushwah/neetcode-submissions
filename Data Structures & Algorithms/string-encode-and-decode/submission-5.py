class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        delimiter = ";"
        for w in strs:
            encoded_str += w + delimiter
        return encoded_str
    
    def decode(self, strs) -> List[str]:
        res = []
        word = ""
        for c in strs:
            if c != ';':
                word += c
            else:
                res.append(word)
                word = ""
        return res

            



