class Solution(object):
    def isPalindrome(self, x):
        original = x
        reversed = 0
        while original > 0:
            digit = original % 10
            reversed = reversed * 10 + digit
            original = original//10

        if (x == reversed):
            return True
        else:
            return False       

        """
        :type x: int
        :rtype: bool
        """
        