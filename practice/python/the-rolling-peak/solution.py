def max_avg_subarray(nums, k):
  nums_length = len(nums)
  window = sum(nums[:k])
  best = window
  if nums_length < k or k <= 0:
    return None
  for i in range(k, len(nums)):
    window += nums[i] - nums[ i - k]
    best = max(best, window)
  return best / k
  
