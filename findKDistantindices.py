# Python3 code to implement the above approach
# function to find the most frequent element
def mostFrequent(nums, K, X):
  
    # a dictionary/map to store the counts of frequency
    m = dict()
    for i in range(len(nums) - K):
        if nums[i + K] in m:
            m[nums[i + K]] += 1
        else:
            m[nums[i + K]] = 1
        if (i - K >= 0):
            if (nums[i - K] in m):
                m[nums[i - K]] += 1
            else:
                m[nums[i - K]] = 1

        # initialize variable answer to store the
        # most frequent element
        ans = 0
        count = 0
        for i in m:
            if m[i] > count:
                ans = i
                count = m[i]
                
        # return ans
        return ans

# Driver Code
nums = [1, 100, 200, 1, 100]
K = 1
X = 1

# Function Call
print(mostFrequent(nums, K, X))

# This code is contributed by phasing17
