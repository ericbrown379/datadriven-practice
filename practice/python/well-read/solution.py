def max_reading_points(books):
  best = {}
  for book in books.values():
    category = book["category"]
    points = book["points"]
    if category not in best or points > best[category]:
      best[category] = points
      
  if len(best) < 3:
    return 0
  
  return sum(sorted(best.values(), reverse=True)[:3])
