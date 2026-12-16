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
        while i < len(strs):
            j = i
            while strs[j] != '#':
                j = j + 1
            length = int(strs[i:j])

            i = j+1
            word = strs[i:i+length]
            res.append(word)
            
            i = i+ length

        return res

            



