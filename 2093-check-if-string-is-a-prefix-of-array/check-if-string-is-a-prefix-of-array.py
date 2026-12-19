class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        if words[0] not in s:
            return False
        
        s_length = len(s)
        words_length = len(words)

        b=""
        for i in range(len(words)):
            if words[i] in s and len(b)<s_length:
                b+=words[i]
            else:
                break

        

        if b == s:
            return True
        else:
            return False