def run_length_encoding(s: str):
  slow = 0
  result = []
  for fast in range(1, len(s) + 1):        
    if fast == len(s) or s[fast] != s[slow]:
      result.append(s[slow] + str(fast - slow))
      slow = fast               
  return "".join(result)
      
      
      
  return 0
