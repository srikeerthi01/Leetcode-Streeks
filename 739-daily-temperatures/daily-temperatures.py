class Solution(object):
    def dailyTemperatures(self, temperatures):
        st = []
        n = len(temperatures)
        ans = [0] * n

        for i in range(n):
            while st and temperatures[i] > temperatures[st[-1]]:
                prev = st.pop()
                diff = i - prev
                ans[prev] = diff
            st.append(i)
        return ans