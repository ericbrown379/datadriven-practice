def forward_fill(values: list) -> list:
  slow = 0
  for fast in range(1, len(values)):
    if values[fast] == None:
      values[fast] = values[slow]
    slow = fast 
  return values
