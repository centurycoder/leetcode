class Solution:
    def isHappy(self, n: int) -> bool:
        result = self.sumOfDigitSquares(n)
        faster = self.sumOfDigitSquares(result)
        while result!= 1 and faster !=1:
            result = self.sumOfDigitSquares(result)
            faster = self.sumOfDigitSquares(faster)
            faster = self.sumOfDigitSquares(faster)
            if result == faster:
                return False
        return True


    def sumOfDigitSquares(self, n: int) -> int:
        result = 0
        for digit in str(n):
            value = digit
            result += value * value
        return result

        