class Solution:
    def isPalindrome(self, s: str) -> bool:
        emp=''
        for c in s:
            if c.isalnum():
                emp+=c.lower()
        return emp == emp[::-1]


