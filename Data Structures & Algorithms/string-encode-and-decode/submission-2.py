class Solution:

    def encode(self, strs: List[str]) -> str:
        enc = ""
        for i in strs:
            enc+= f"{len(i)}${i}"
        return enc

    def decode(self, s: str) -> List[str]:
        arr = []
        i = 0                      # i = where the current chunk starts
        while i < len(s):
            j = i                  # j starts at the chunk start
            while s[j] != "$":     # slide j right until it lands on "$"
                j += 1
            # now: s[i:j] is the digits, e.g. "5"
            # your turn: length, word, append, move i
            length = int(s[i:j])
            word = s[j+1:j+length+1]
            arr.append(word)
            i = j+1+length
        return arr
