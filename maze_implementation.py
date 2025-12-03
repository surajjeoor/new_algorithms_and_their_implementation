def read_maze_from_file(file_path):
    """
    Reads a maze from a text file and returns it as a 2D list.
    
    Args:
        file_path (str): The path to the maze text file.
    """
    try:
        with open(file_path, 'r') as file:
            maze = [list(line.rstrip('\n')) for line in file if line.rstrip('\n') != ""]
        if not maze:
            print(f"Error: Maze file '{file_path}' is empty.")
            raise SystemExit
        num_cols_top_row = len(maze[0])
        for row in maze:
            if len(row) != num_cols_top_row:
                print("Error: Inconsistent row lengths in maze file.")
                raise SystemExit
        return maze
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        raise SystemExit
    
def print_maze(maze):
    """
    Prints the maze to the console.
    
    Args:
        maze (list of list of str): The 2D list representing the maze.
    """
    for row in maze:
        print(''.join(row))

if __name__ == "__main__":
    maze_file = 'modest_maze.txt'  # Example maze file path
    maze = read_maze_from_file(maze_file)
    print_maze(maze)