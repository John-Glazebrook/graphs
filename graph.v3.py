from collections import UserDict

class Node:
  pass

class Person(Node):
  def __init__(self, name):
    self.name = name
    self.connections = {}
    
  def __repr__(self):
    return self.name

class UserGraph(UserDict):
  def are_friends(self, a, b):
    if a in self.data:
      if b in self.data[a].connections:
        return True
    return False

  def add_edge(self, a, b, weight):
    if a not in self:
      self.data[a] = a
      
    if b not in self:
      self.data[b] = b

    a.connections[b] = weight
    b.connections[a] = weight


jim    = Person("Jim")
harry  = Person("Harry Potter")
sid    = Person("Sid Vicious")
billy  = Person("Billy Kemper")
sally  = Person("Sally Phillips")
hannah = Person("Hannah Fry")

# OLD CODE:
#graph = UserGraph({
#  jim:    [harry, billy],
#  hannah: [sid, harry, jim],
#  sid:    [],
#  billy:  [sally, hannah]
#})

graph = UserGraph()
graph.add_edge(jim,    harry,  5)
graph.add_edge(jim,    billy,  2)
graph.add_edge(hannah, sid,    3)
graph.add_edge(hannah, harry,  1)
graph.add_edge(hannah, jim,    4)
graph.add_edge(billy,  sally,  6)
graph.add_edge(billy,  hannah, 2)

# get friend lists:
print("Jim has edges to Nodes:", graph.get(jim).connections)
print("Hannah  has edges to Nodes:", graph.get(hannah).connections)

if graph.are_friends(hannah, jim):
    print("Hannah and Jim are friends")

print("Billy friends with Hannah?", graph.are_friends(hannah, billy))
