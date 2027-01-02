"""Day 29: number of islands."""


def num_islands(grid):
    """Count groups of connected land cells ('1') in a grid."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or visited[r][c]:
                continue
            islands += 1
            stack = [(r, c)]
            visited[r][c] = True
            while stack:
                x, y = stack.pop()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and grid[nx][ny] == "1"
                        and not visited[nx][ny]
                    ):
                        visited[nx][ny] = True
                        stack.append((nx, ny))
    return islands


if __name__ == "__main__":
    grid1 = [
        list("11110"),
        list("11010"),
        list("11000"),
        list("00000"),
    ]
    assert num_islands(grid1) == 1
    print(num_islands(grid1))

    grid2 = [
        list("11000"),
        list("11000"),
        list("00100"),
        list("00011"),
    ]
    assert num_islands(grid2) == 3
    print(num_islands(grid2))

    assert num_islands([]) == 0
    print(num_islands([]))
