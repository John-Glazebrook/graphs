from collections import UserDict

class Node:
  pass

class Person(Node):
  def __init__(self, name):
    self.name = name
    
  def __repr__(self):
    return self.name

class UserGraph(UserDict):
  def are_friends(self, a, b):
    for person in self.get(a):
      if person == b:
        return True
    return False

jim    = Person("Jim")
harry  = Person("Harry Potter")
sid    = Person("Sid Vicious")
billy  = Person("Billy Kemper")
sally  = Person("Sally Phillips")
hannah = Person("Hannah Fry")

graph = UserGraph({
  jim:    [harry, billy],
  hannah: [sid, harry, jim],
  sid:    [],
  billy:  [sally, hannah]
})

# get friend lists:
print(graph.get(jim))
print(graph.get(hannah))

# does Hannah know Jim?
if graph.are_friends(hannah, jim):
    print("Hannah and Jim are friends")

