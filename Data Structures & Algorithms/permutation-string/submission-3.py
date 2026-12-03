class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #we like use a set compare the set to the window 

        if len(s1) > len(s2):
            return False

        countS1 = collections.Counter(s1)

        countS2 = collections.Counter(s2[:len(s1) - 1])

        left = 0
        for right in range(len(s1)-1, len(s2)):
            #update our counter, grabbing the n element
            if s2[right] in countS2:
                countS2[s2[right]] += 1
            else:
                countS2[s2[right]] = 1

            print(countS2)

            #check
            if countS2 == countS1:
                return True


            #remove tail for next iteration
            countS2[s2[left]] -= 1
            if countS2[s2[left]] == 0:
                del countS2[s2[left]]
            left += 1
        return False
            
            
        




        