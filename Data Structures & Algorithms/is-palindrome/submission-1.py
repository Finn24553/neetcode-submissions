import math as m
class Solution:
    def isPalindrome(self, s: str) -> bool:
        izq=0
        der=len(s)-1

        s=s.lower()

        while izq < der: 

            while izq < der and not s[izq].isalnum():
                izq += 1
            while izq < der and not s[der].isalnum():
                der -= 1

            if s[izq] != s[der]:
                print(s[izq],"_",izq)
                print(s[der],"_",der)
                return False

            der -= 1
            izq += 1

        return True