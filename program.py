""" two sum problem """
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
