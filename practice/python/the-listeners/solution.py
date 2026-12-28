class EventEmitter:
  def __init__(self):
    self.listeners = {}

  def on(self, event, listener):
    self.listeners.setdefault(event, []).append(listener)

  def off(self, event, listener):
    registered = self.listeners.get(event, [])
    if listener in registered:
      registered.remove(listener)

  def emit(self, event, payload):
    return [payload for _ in self.listeners.get(event, [])]
  
  
def event_broadcaster(op_names: list[str], op_args: list[list]) -> list:
  emitter = None
  results = []

  for name, args in zip(op_names, op_args):
    if name == "EventEmitter":
      emitter = EventEmitter()
      results.append(None)
    elif name == "on":
      results.append(emitter.on(*args))
    elif name == "off":
      results.append(emitter.off(*args))
    elif name == "emit":
      results.append(emitter.emit(*args))

  return results
