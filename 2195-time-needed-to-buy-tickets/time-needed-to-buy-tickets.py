class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        n = len(tickets)
        q = deque(range(n))
        timeTaken = 0
        while tickets[k] >0:
            tickets[q[0]] -= 1
            timeTaken += 1
            x  = q.popleft()
            if tickets[x] > 0:
                q.append(x)
        return timeTaken
        # tickets taking , we need to find the time taken for the k person(whom we need to check) to take all the tickets he need. a person after taking one ticket should leave the queue and again join the same queue at the end to take the total tickets he need.



        