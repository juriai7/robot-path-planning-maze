import json
import random

class MapServer:
    def __init__(self, rows=8, cols=8, object_x=None, object_y=None, target_x=None, target_y=None):
        """Initializes the MapServer environment."""
        self.rows = rows
        self.cols = cols
        self.start_x = 0
        self.start_y = 0
        
        # Default starting locations (will be overridden by load or randomization)
        self.object_x = object_x if object_x is not None else random.randint(0, rows-1)
        self.object_y = object_y if object_y is not None else random.randint(0, cols-1)
        self.target_x = target_x if target_x is not None else random.randint(0, rows-1)
        self.target_y = target_y if target_y is not None else random.randint(0, cols-1)

        self.maze = [] 
        self.generate_maze()
        print(f"MapServer: Initialized {self.rows}x{self.cols}.")

    def generate_maze(self):
        """Generates a perfect maze and sets object/target state."""
        # Walls format: [Right, Top, Left, Down]. 'found': 1=Object, -1=Target, 0=None
        self.maze = [[{'walls': [1, 1, 1, 1], 'found': 0, 'coords': (r, c), 'cost': 1} 
                      for c in range(self.cols)] for r in range(self.rows)]
        
        # Set Object and Target locations
        self.maze[self.object_x][self.object_y]['found'] = 1
        self.maze[self.target_x][self.target_y]['found'] = -1

        # Recursive Backtracker for maze path creation
        visited = set()
        stack = [(self.start_x, self.start_y)]
        visited.add((self.start_x, self.start_y))

        while stack:
            current_r, current_c = stack[-1]
            directions = [
                (0, 1, 0, 2), (-1, 0, 1, 3), (0, -1, 2, 0), (1, 0, 3, 1) 
            ]
            possible_moves = []
            for dr, dc, wall_curr, wall_neigh in directions:
                nr, nc = current_r + dr, current_c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols and (nr, nc) not in visited:
                    possible_moves.append((nr, nc, wall_curr, wall_neigh))

            if possible_moves:
                nr, nc, wc, wn = random.choice(possible_moves)
                self.maze[current_r][current_c]['walls'][wc] = 0
                self.maze[nr][nc]['walls'][wn] = 0
                visited.add((nr, nc))
                stack.append((nr, nc))
            else:
                stack.pop()
        
        print("MapServer: Maze structure created.")

    # --- API Methods expected by other files ---
    def getRoom(self, row, col):
        """Returns cell information (walls, found, cost)."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.maze[row][col]
        return None

    def getSize(self):
        """Returns the maze dimensions (rows, cols)."""
        return (self.rows, self.cols)
    
    def save_maze(self, filename):
        """Saves the current maze configuration to a JSON file."""
        data = {
            "rows": self.rows, "cols": self.cols,
            "start": [self.start_x, self.start_y],
            "object": [self.object_x, self.object_y],
            "target": [self.target_x, self.target_y],
            "maze": self.maze
        }
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"MapServer: Maze Saved successfully to {filename}.")
        except Exception as e:
            print(f"MapServer: Error saving file: {e}")

    def load_from_file(self, filename):
        """Loads a maze from a JSON file, overriding current parameters."""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            self.rows = data['rows']
            self.cols = data['cols']
            self.start_x, self.start_y = data['start']
            self.object_x, self.object_y = data['object']
            self.target_x, self.target_y = data['target']
            
            # Use 'found' key as required by the project specifications
            if 'maze' in data and data['maze']:
                # Filter out any incorrect 'obj' keys if they were manually created
                self.maze = [[{k: v for k, v in cell.items() if k != 'obj'} 
                              for cell in row] for row in data['maze']]
            
            print("MapServer: Maze Loaded successfully.")
        except Exception as e:
            print(f"MapServer: Load Error: {e}. Generating new maze.")
            self.generate_maze()