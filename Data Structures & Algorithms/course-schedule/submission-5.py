class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #first we can make an adjacency map, with the courses as keys and requirements as values
        #then we run dfs on each node, if we cannot complete a course we return false
        #otherwise we return true at the end, once every course is proven to be correct

        #a course can be completed if all of its prerequisites can be completed
        #a course with no prerequisites can be completed
        #once we discover a course can be completed, we can set its prereqs to empty so if it is checked by another course, we can save tiem bc we know its completable
        #the logic is that we complete a walk on each course, and while walking if we encounter a node we already seen before on our path, we can't copmplete this pre req bc it hasn't been satisfied yet



        adjMap = {x : [] for x in range(numCourses)}
        visited = set()

        for course, prereq in prerequisites:
            adjMap[course].append(prereq)
        

        def dfs(course):
            if adjMap[course] == []:
                return True
            if course in visited:
                return False
            
            visited.add(course)
            
            for prereq in adjMap[course]:
                if not dfs(prereq):
                    return False
            #if we made it here that means we are good to proceed, the course is satisfiable
            adjMap[course] = []
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True



        