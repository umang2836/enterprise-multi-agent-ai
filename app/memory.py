from collections import defaultdict,deque
class SharedMemory:
    def __init__(self,max_items=8):self.store=defaultdict(lambda:deque(maxlen=max_items))
    def add(self,sid,role,content):self.store[sid].append({"role":role,"content":content})
    def history(self,sid):return list(self.store[sid])
    def clear(self,sid):self.store.pop(sid,None)
