class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adjMap = { i : [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            adjMap[course].append(prereq) 
        #to detect cycles we have to track which nodes we've visited on a path using a set

        seen = set()

        def dfs(course):
            if adjMap[course] == []:
                return True

            if course in seen:
                return False

            seen.add(course)

            
            for prereqs in adjMap[course]:
                if not dfs(prereqs):
                    return False
            
            adjMap[course] = []
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True

        