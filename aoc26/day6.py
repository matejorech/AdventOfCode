with open("input.txt", "r") as f:
    lines = f.readlines()

class Light:
    def __init__(self, id):
        self.id = id
        self.neighbors = []

    def add_neighbor(self, light):
        self.neighbors.append(light)

    def delete_neighbor(self, light):
        for n in self.neighbors:
            if n is light:
                self.neighbors.remove(n)
                
    def delete(self):
        for n in self.neighbors:
            n.delete_neighbor(self)
    
    def __str__(self):
        return f"Light {self.id}, neighbors: {[n.id for n in self.neighbors]}"

    def __repr__(self):
        return self.__str__()
     
edges = []
corners = []

lights = dict()


for line in lines:
    parts = line.strip().split("-")

    id = parts[0]
    neighbors = parts[1].split(",")

    light = lights.get(id)

    if light == None:
        light = Light(id)
        lights[id] = light

    for n in neighbors:
        neighbor = lights.get(n)
        if neighbor == None:
            neighbor = Light(n)
            lights[n] = neighbor

        neighbor.add_neighbor(light)
        light.add_neighbor(neighbor)


for l in lights.values():
    if len(l.neighbors) == 2:
        corners.append(l)
    if len(l.neighbors) == 3:
        edges.append(l)

grid_size = len(edges) // 4 + 2

while grid_size > 1:
    for corner in corners:
        lights.pop(corner.id)
        corner.delete()
    for edge in edges:
        lights.pop(edge.id)
        edge.delete()

    corners = []
    edges = []

    for l in lights.values():
        if len(l.neighbors) == 2:
            corners.append(l)
        if len(l.neighbors) == 3:
            edges.append(l)

    grid_size -= 2

print(lights.values())
