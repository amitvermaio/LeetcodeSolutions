class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        flag = [False for _ in range(101)]
        for bulb in bulbs:
            flag[bulb] = not flag[bulb]
        
        ans = []
        for i, f in enumerate(flag):
            if f is True:
                ans.append(i)

        return ans