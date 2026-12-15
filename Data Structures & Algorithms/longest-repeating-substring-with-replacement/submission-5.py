class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #we can use a sliding window approach
        #we can use a hashmap to track the current char count in the substring
        #we can "replace" the character that is most frequent in our substring to create the longest possible substring
        #from there, our substring will be invalid if the length of the substring minus the most frequent character is greater than k, which means we've run out of k replacements



        left = 0
        right = 0

        length = 0
        counts = collections.defaultdict(int)

        while right < len(s):
            counts[s[right]] += 1

            while (right - left + 1) - max(counts.values()) > k:
                counts[s[left]] -= 1
                left += 1
            
            length = max(length, right - left + 1)
            right += 1
        
        return length

        
        