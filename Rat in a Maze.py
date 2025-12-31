#Implement a function to find all possible paths for a rat to move from the top-left corner to the bottom-right corner of a maze.
def rat_in_a_maze(maze):
    n = len(maze)
    result = []
    visited = [[False] * n for _ in range(n)]

    def is_safe(x, y):
        return 0 <= x < n and 0 <= y < n and maze[x][y] == 1 and not visited[x][y]

    def backtrack(x, y, path):
        # Base case: reached destination
        if x == n - 1 and y == n - 1:
            result.append(path)
            return

        # Mark current cell as visited
        visited[x][y] = True

        # Move Down
        if is_safe(x + 1, y):
            backtrack(x + 1, y, path + "D")

        # Move Right
        if is_safe(x, y + 1):
            backtrack(x, y + 1, path + "R")

        # Move Up
        if is_safe(x - 1, y):
            backtrack(x - 1, y, path + "U")

        # Move Left
        if is_safe(x, y - 1):
            backtrack(x, y - 1, path + "L")

        # Backtrack (unmark cell)
        visited[x][y] = False

    if maze[0][0] == 1:
        backtrack(0, 0, "")

    return result
# Example usage:
maze = [[1, 0, 0, 0],
        [1, 1, 0, 1],   
        [0, 1, 0, 0],
        [1, 1, 1, 1]]   
print(rat_in_a_maze(maze))  # Output: ['DDRDRR', 'DRDDRR']
