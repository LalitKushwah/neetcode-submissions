class Solution:

    def encode_algo(self, w):
        length = len(w)
        return str(length) + '#' + w

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for w in strs:
            encoded_str += self.encode_algo(w)
        return encoded_str
    
    def decode(self, strs) -> List[str]:
        res = []
        word = ""
        i = 0
        for index,c in enumerate(strs):
            if c == '#':
                length = int(strs[index-1])
                itr = index + length
                temp = index
                while temp != itr:
                    word += strs[temp + 1]
                    temp += 1
                res.append(word)
                word = ""     
        return res

            



