class TimeMap:

    def __init__(self):
        self.timemap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timemap: return ""

        l = 0
        r = len(self.timemap[key]) - 1

        while l <= r:
            mid = l + (r - l) // 2

            if r - l <= 1:
                if self.timemap[key][r][0] <= timestamp:
                    return self.timemap[key][r][1]
                elif self.timemap[key][l][0] <= timestamp:
                    return self.timemap[key][l][1]
                else:
                    return ""

            if timestamp > self.timemap[key][mid][0]:
                l = mid
            elif timestamp < self.timemap[key][mid][0]:
                r = mid
            else:
                return self.timemap[key][mid][1]