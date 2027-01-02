def distribute(values: list[int], containers: list[str]) -> list[dict]:
  counts = {}
  for value in values:
    counts[value] = counts.get(value, 0) + 1
  result = []
  for i , value in enumerate(sorted(counts)):
    container = containers[ i % len(containers)]
    size = 1 if container == "set" else counts[value]
    result.append({"values": [value] * size, "container": container})
  return result
