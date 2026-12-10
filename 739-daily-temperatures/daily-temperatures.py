class Solution(object):
    def dailyTemperatures(self, temperatures):
        st = []
        n = len(temperatures)
        ans = [0] * n

        for i in range(n):
            while st and temperatures[i] > temperatures[st[-1]]:
                ans[st[-1]] = i - st[-1]
                st.pop()
            

            st.append(i)
        return ans