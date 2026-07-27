maze = {
    "A": ["B", "C"],   # A = Entrance
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["G"],
    "F": ["H"],
    "G": [],
    "H": []            # H = Notebook room
}

def dfs_find_path(maze, start, goal, path=None):
    if path is None:
        path = [start]
    else:
        path = path + [start]

    print("Visiting", start, " | Path so far:", path)

    if start == goal:
        return path
    for neighbor in maze[start]:
        if neighbor not in path:
            result = dfs_find_path(maze, neighbor, goal, path)
            if result:
                return result
            
    return None
print(dfs_find_path(maze, "A", "H"))
# Where does Aliah start?
# answer: she starts in entrance and goes to first room.

# Which room does DFS visit first?
# answer: she first visit the rooms in entrance which is the room B in A = entrance

# What path does Aliah follow before reaching the notebook?
# answer: she goes entrance A -> check B first and goes to D = deadend -> check E -> check G=deadend, goes to A and go C -> goes F -> H notebookroom.

# Why does DFS go deep before checking other rooms?
# answer: she check deeply to assure that other rooms are clear or deadend, until she reach the right room

# What happens if a room has no unvisited neighbor?
# answer: so my understanding is, example we start in entrance and B is not yet visited so we will check/visit it untill deadend to verify if its the right room or not.
# in summary it will check unvisited first before going to other unvisited rooms.
