""" OUR DSA Strategy for 30 days challenge 
1. Understand the question
   Explain the problem in your own words.
2. Identify input and output
   Write down what we receive and what we must return.
3. Think of a simple example
   Solve it manually without writing code.
4. Derive the logic
   Decide what needs to be remembered, checked or updated.
5. Choose the DSA approach
   Arrays, Hash Maps, Two Pointers, Greedy, etc.
6. Write pseudocode
   Explain the steps in plain English.
7. Convert into Python
   Write the code independently.
8. Test and optimize
   Debug, analyze complexity and improve.
   """


"""  Day1 two sum problem """
def tuo_sums(nums,target):
    for i in range(len(nums)):
        first=nums[i]
        second=target-first
        if second in nums[i+1:]:
            return [i,nums.index(second,i+1)]


""" two sum dictionary approch"""
def two_sum_dict(nums,target):
    seen={}
    for i in range(len(nums)):
        first=nums[i]
        second=target-first
        if second in seen:
            return [seen[second],i]
        seen[nums[i]]=i


""" Day2 Palindrome Problem  o(n) time complexity o(n) space complexity """
def is_palindrome(s):
    a=s.lower()
    b=a[::-1]
    if a==b:
        return True
    else:
        return False

""" Palindrome Problem using two pointer approach o(n) time complexity o(1) space complecity"""
def is_palindrome_two_pointer(s):
    left=0
    right=len(s)-1
    while left<right:
        if s[left].lower()==s[right].lower():
            left+=1
            right+=1
        else:
            return False
    return True

"""Day3 string anagram problem with using dictinory o(n) time complexity o(n) space complexity """
def frequency_counting(string):
    count={}
    for char in string:
        if char in count:
            count[char]+=1
        else:
            count[char]=1
    return count
def is_anagram(s1,s2):
    if len(s1)!=len(s2):
        return False
    count_s1=frequency_counting(s1)
    count_s2=frequency_counting(s2)
    return count_s1==count_s2
"""DAY4 when to buy a stock when to sell a stockusing greedy approach o(n) time complexity o(1) space complexity"""
def max_profit(a):
    min_price=a[0]
    max+profit=0
    if len(a)==0:
        return 0
    for i in range(1,len(a)):
        if a[i]<min_price:
            min_price=a[i]
        profit=a[i]-max_profit
        if profit>max_profit:
            max_profit=profit
    return max_profit


"""Day5 # Assign Cookies

You are given two arrays:

- `g` = Children's minimum cookie requirements.
- `s` = Available cookie sizes.

Each child can receive only one cookie. A child is satisfied if the cookie size is greater than or equal to their requirement.

**Return the maximum number of children who can be satisfied.**

**Example:**

```python
g = [1, 2, 3]
s = [1, 1, 2]

Output: 2
```

**Function:**

```python
def find_content_children(g, s):
    pass
```"""

def find_content_children(g, s):
    g.sort()
    s.sort()
    count=0
    i=0
    j=0
    while i<len(g) and j<len(s):
        if s[j]>=g[i]:
            count+=1
            i+=1
            j=+1
        else:
            j+=1
    return count


"""Day6 A lemonade costs ₹5. Customers pay using ₹5, ₹10, or ₹20 notes. You start with no change and must return the correct change to each customer in order.

Write a function `lemonade_change(bills)` that returns `True` if every customer can receive correct change, otherwise `False`."""
def lemonde_change(p):
    five=0
    ten=0
    for i in range(len(p)):
        if p[i]==5:
            five+=1
        elif p[i]==10:
            if five>0:
                five-=1
                ten+=1
            else:
                return False
        else:
            if ten>0 and five>0:
                ten-=1
                five-=1
            elif five>=3:
                five-=3
            else:
                return False
    return True 


    """Given a string `s` containing `()`, `{}`, and `[]`, return `True` if all brackets are correctly matched and closed in the proper order; otherwise, return `False`."""
    
def is_valid(s):
    stack = []

    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:

        # Opening bracket
        if char not in pairs:
            stack.append(char)

        # Closing bracket
        else:
            if not stack:
                return False

            if stack[-1] == pairs[char]:
                stack.pop()
            else:
                return False

    # All brackets must be matched
    return len(stack) == 0


"""DAY8"""
"""DAY9"""
"""DAy10"""
"""DAY11"""
"""DAY12"""
