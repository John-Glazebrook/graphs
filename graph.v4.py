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
        if a in self.data and b in self.data[a].connections:
            return self.data[a].connections[b][0] == "Friend"
        return False

    def add_relationship(self, person1, person2, relationship, weight=1):
        if person1 not in self:
            self.data[person1] = person1
        if person2 not in self:
            self.data[person2] = person2
        person1.connections[person2] = (relationship, weight)
        person2.connections[person1] = (relationship, weight)

    def recommend_friends(self, person):
        recommendations = set()
        friends = set(p for p, (rel, _) in self.data[person].connections.items() if rel == "Friend")

        for friend in friends:
            for friend_of_friend, (rel, _) in self.data[friend].connections.items():
                if rel == "Friend" and friend_of_friend not in friends and friend_of_friend != person:
                    recommendations.add(friend_of_friend)

        return recommendations

    def display(self):
        for person, node in self.data.items():
            print(f"{person}:")
            for connection, (relationship, weight) in node.connections.items():
                print(f"  - {relationship} of {connection} (weight: {weight})")
            print()

# Create people
jim    = Person("Jim")
harry  = Person("Harry Potter")
sid    = Person("Sid Vicious")
billy  = Person("Billy Kemper")
sally  = Person("Sally Phillips")
hannah = Person("Hannah Fry")

# Create and populate the graph
graph = UserGraph()
graph.add_relationship(jim,    harry,  "Friend", 5)
graph.add_relationship(jim,    billy,  "Colleague", 2)
graph.add_relationship(hannah, sid,    "Friend", 3)
graph.add_relationship(hannah, harry,  "Spouse", 1)
graph.add_relationship(hannah, jim,    "Friend", 4)
graph.add_relationship(billy,  sally,  "Sibling", 6)
graph.add_relationship(billy,  hannah, "Friend", 2)

# Display the graph
print("Relationship Graph:")
graph.display()

# Demonstrate friend connections
print("\nDemonstrating friend connections:")
print("Jim has relationships with:", [f"{person} ({rel})" for person, (rel, _) in graph.get(jim).connections.items()])
print("Hannah has relationships with:", [f"{person} ({rel})" for person, (rel, _) in graph.get(hannah).connections.items()])
if graph.are_friends(hannah, jim):
    print("Hannah and Jim are friends")
print("Billy friends with Hannah?", graph.are_friends(billy, hannah))

# Recommend friends for Jim
jim_recommendations = graph.recommend_friends(jim)
print(f"\nFriend recommendations for {jim}:")
for recommendation in jim_recommendations:
    print(f"- {recommendation}")