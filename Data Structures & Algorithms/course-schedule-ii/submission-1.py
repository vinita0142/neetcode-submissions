class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        topo=[]

        adj=[[] for _ in range(numCourses)]
        indegree=[0]*numCourses
        q=deque()
        for course,pre in prerequisites:
            adj[pre].append(course)
            indegree[course]+=1

        for course in range(numCourses):
            if indegree[course]==0:
                q.append(course)
        

        while q:
            node=q.popleft()
            topo.append(node)

            for nei in adj[node]:
                indegree[nei]-=1

                if indegree[nei]==0:
                    q.append(nei)
        if len(topo)==numCourses:
            return topo
        else: 
            return []
