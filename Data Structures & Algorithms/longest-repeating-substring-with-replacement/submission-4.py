class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #we can use a sliding window approach
        #keeping track of how many replacements we have left
        #we can also keep track of our substring, so when we shift our sliding window we remove the elements outside
        #so if the window shifts and we lose a character we replaced, we can get one replacement back

        length = 0
        counts = collections.defaultdict(int) #each count set to 0

        left = 0
        right = 0
        while right < len(s):
            counts[s[right]] += 1

            
            #our window is invalid if the length - the most frequent character is greater than k
            # the difference between this problem and max consecutive ones is that this problem accounts for various possible chars that could create longerst string while max consecutive ones is only concerning two variables, 0 and 1?

            if (right - left + 1) - max(counts.values()) > k:
                counts[s[left]] -= 1
                left += 1
            
            length = max(length, right - left + 1)

            right += 1
        return length


        