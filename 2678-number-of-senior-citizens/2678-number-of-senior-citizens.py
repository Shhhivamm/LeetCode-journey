class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count = 0
        for ch in details:
            num1 = ch[11]
            num2 = ch[12]
            age = int(num1 + num2)
            if age > 60:
                count += 1
        return count