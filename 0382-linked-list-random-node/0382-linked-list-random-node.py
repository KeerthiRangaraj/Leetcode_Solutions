import random

class Solution(object):
    def __init__(self, head):
        self.head = head

    def getRandom(self):
        ans = 0
        p, i = self.head, 0

        while p:
            if random.randint(0, i) == 0:
                ans = p.val

            p = p.next
            i += 1

        return ans