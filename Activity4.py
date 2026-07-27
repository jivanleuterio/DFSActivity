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