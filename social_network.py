class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''

    def __init__(self, name):
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        # Prevent duplicate friendships
        if friend not in self.friends:
            self.friends.append(friend)


class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''

    def __init__(self):
        self.people = {}

    def add_person(self, name):
        if name in self.people:
            print(f"{name} already exists in the network.")
        else:
            self.people[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        if person1_name not in self.people:
            print(f"Friendship not created. {person1_name} doesn't exist!")
            return
        if person2_name not in self.people:
            print(f"Friendship not created. {person2_name} doesn't exist!")
            return

        person1 = self.people[person1_name]
        person2 = self.people[person2_name]

        person1.add_friend(person2)
        person2.add_friend(person1)

    def print_network(self):
        for person in self.people.values():
            friend_names = [friend.name for friend in person.friends]
            print(f"{person.name} is friends with: {', '.join(friend_names)}")


# Test your code here

network = SocialNetwork()

# Add people
network.add_person("Alex")
network.add_person("Jordan")
network.add_person("Morgan")
network.add_person("Taylor")
network.add_person("Casey")
network.add_person("Riley")

# Test duplicate person
network.add_person("Alex")

# Create friendships (8+)
network.add_friendship("Alex", "Jordan")
network.add_friendship("Alex", "Morgan")
network.add_friendship("Jordan", "Taylor")
network.add_friendship("Morgan", "Casey")
network.add_friendship("Taylor", "Riley")
network.add_friendship("Casey", "Riley")
network.add_friendship("Morgan", "Riley")
network.add_friendship("Alex", "Taylor")

# Test edge case (non-existent person)
network.add_friendship("Jordan", "Johnny")

# Print network
network.print_network()


"""
DESIGN MEMO

A graph is the best data structure for representing a social network because
social relationships are naturally connections between people. In this program,
each person is a node and each friendship is an edge. Since friendships go both
ways, a graph makes it easy to model those bidirectional relationships. Using an
adjacency list (a dictionary of people where each person has a list of friends)
allows us to efficiently store and manage these connections.

A list alone would not work well because it would only store people without
clearly representing how they are connected. We would have to search through
multiple lists to find relationships, which would be inefficient. A tree would
also not be a good choice because trees are hierarchical, meaning each node has
a parent-child structure. Social networks are not hierarchical—people can have
many equal friendships without a single root.

One trade-off I noticed is that while adding people and friendships is quick,
printing the entire network requires looping through everyone and their friends.
However, the adjacency list is memory-efficient and works well for networks
where not everyone is connected to everyone else.
"""