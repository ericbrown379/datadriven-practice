def hourly_event_counts(logs: list[tuple[str, str]]) -> dict[str, dict[str, int]]:
  counts = {}
  
  for timestamp, event in logs:
    hour = timestamp[:13]
    hour_counts = counts.setdefault(hour, {})
    hour_counts[event] = hour_counts.get(event, 0) + 1
  return counts
    
  
