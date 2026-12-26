class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        flag = [False] * 101

        for bulb in bulbs:
            flag[bulb] = not flag[bulb]

        return [i for i, is_on in enumerate(flag) if is_on]