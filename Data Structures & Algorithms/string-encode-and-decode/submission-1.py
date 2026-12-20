class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ''
        for s in strs:
            if str != '':
                if encoded_str == '':
                    encoded_str += s
                else:
                    encoded_str += '\n'+s
        return encoded_str


    def decode(self, s: str) -> List[str]:
        return s.split("\n")
