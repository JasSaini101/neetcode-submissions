class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        # chr(257) == ā

        for word in strs:
            encoded += str(len(word)) + "ā" + word

        #print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:

        decoded = []
        i = 0

        # i will track digit to start length
        # j will find delimeter aka last digit of length and start of word

        while i < len(s):
            # i = 0, j = 2
            # 10#aaaaaaaaaa
            #print(i)
            j = i + 1
            while(s[j] != "ā"):
                j += 1
            #print(j)
            
            length = int(s[i:j])
            #print(length)
            decoded.append(s[j + 1 : j + 1 + length])

            i = j + 1 + length
        
        return decoded
