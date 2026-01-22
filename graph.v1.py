class Node:
  pass

class Person(Node):
  def __init__(self, name):
    self.name = name
    
  def __repr__(self):
    return self.name


jim    = Person("Jim")
harry  = Person("Harry Potter")
sid    = Person("Sid Vicious")
billy  = Person("Billy Kemper")
sally  = Person("Sally Phillips")
hannah = Person("Hannah Fry")

graph = {
  jim:    [harry, billy],
  hannah: [sid, harry, jim],
  sid:    [],
  billy:  [sally, hannah]
}

# get friend lists:
print(graph.get(jim))
print(graph.get(hannah))

# does Hannah know Jim?
for person in graph.get(hannah):
  if person == jim:
    print("Hannah and Jim are friends")

