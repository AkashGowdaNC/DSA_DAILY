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