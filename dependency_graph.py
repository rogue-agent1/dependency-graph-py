from collections import defaultdict, deque
class DependencyGraph:
    def __init__(self): self.deps=defaultdict(set); self.nodes=set()
    def add(self,node,depends_on=None):
        self.nodes.add(node)
        if depends_on:
            for d in depends_on: self.deps[node].add(d); self.nodes.add(d)
    def resolve(self):
        indeg=defaultdict(int)
        for node in self.nodes: indeg.setdefault(node,0)
        for node,deps in self.deps.items():
            for d in deps: indeg[node]  # ensure exists
        for node,deps in self.deps.items(): indeg[node]=len(deps)
        q=deque(n for n in self.nodes if indeg[n]==0)
        order=[]
        while q:
            n=q.popleft(); order.append(n)
            for node in self.nodes:
                if n in self.deps[node]:
                    self.deps[node].remove(n); indeg[node]-=1
                    if indeg[node]==0: q.append(node)
        if len(order)!=len(self.nodes): raise ValueError("Circular dependency")
        return order
if __name__=="__main__":
    g=DependencyGraph()
    g.add('app',['lib','utils']); g.add('lib',['utils']); g.add('utils')
    order=g.resolve()
    assert order.index('utils')<order.index('lib')<order.index('app')
    print(f"Build order: {order}")
    print("All tests passed!")
