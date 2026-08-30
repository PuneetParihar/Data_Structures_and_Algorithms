s = '0214368'

class Solution():
    def largest_string(self,s: str) -> str:
        i= 0
        j= 0

        for k,l in enumerate(s):
            if l!='0':
                i=k
                break

        for k in range(len(s)-1,-1,-1):
            print(k)
            if int(s[k])%2!= 0:
                j=k
                break
        return s[i:j+1]

# a= Solution()
print(Solution().largest_string(s))