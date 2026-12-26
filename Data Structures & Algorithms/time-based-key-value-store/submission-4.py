class TimeMap:

    def __init__(self):
        self.keys = collections.defaultdict(list)
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keys[key].append((timestamp,value))
        
    def get(self, key: str, timestamp: int) -> str:
        
        arr = self.keys[key]
        l,r = 0, len(arr)-1
        t = timestamp
        if len(arr) == 0:
            return ""
        while l <= r:
            m = (l + r) // 2
            if arr[m][0] == t:
                return arr[m][1]
            if arr[m][0] > t:
                r = m - 1
            else:
                l = m + 1
        if l < len(arr) and arr[l][0] < t:
            return arr[l][1]
        if arr[r][0] < t:
            return arr[r][1]
        return ""


        

