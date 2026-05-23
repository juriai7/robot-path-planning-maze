# Robot Path Planning Maze Simulator

![Project Banner](assets/project_banner.png)

A Python Tkinter application that simulates a robot navigating inside a maze. The robot starts from **S**, searches for an object **O**, delivers it to the target **T**, and visualizes the movement path.

## Preview

![Maze Preview](assets/maze_preview.png)

## Mission Workflow

![Mission Workflow](assets/workflow.png)

## Features

- Maze generation using a grid-based map server
- BFS search to locate an unknown object
- BFS shortest path from object to target
- Greedy Best-First Search using Manhattan distance
- Full mission mode: find object, deliver it, and return to start
- Tkinter GUI visualization with animated robot movement
- Save and load maze data using JSON

## Algorithms Used

- **Breadth-First Search (BFS):** Used to explore the maze and find the object.
- **BFS Shortest Path:** Used when the start and goal are already known.
- **Greedy Best-First Search:** Uses Manhattan distance to move toward the goal faster.

## Project Files

```text
robot_path_planning_github/
├── assets/
│   ├── project_banner.png
│   ├── maze_preview.png
│   └── workflow.png
├── main.py          # Main application and mission logic
├── algo.py          # BFS and Greedy search algorithms
├── server.py        # Maze generation, saving, and loading
├── visual.py        # Tkinter maze visualization
├── maze_data.json   # Saved maze sample
└── README.md        # Project documentation
```

## How to Run

1. Make sure Python is installed.
2. Clone this repository:

```bash
git clone https://github.com/YOUR-USERNAME/robot-path-planning-maze.git
cd robot-path-planning-maze
```

3. Run the project:

```bash
python main.py
```

> Tkinter usually comes installed with Python. If it is missing on Linux, install it with:

```bash
sudo apt-get install python3-tk
```

## GUI Buttons

- **New Maze:** Generate a new random maze.
- **Run BFS (S→O→T):** Find the object using BFS, then deliver it using BFS.
- **Run Greedy (S→O→T):** Find the object using BFS, then deliver it using Greedy search.
- **Run Full Mission:** Find, deliver, and return to start.
- **Save Maze:** Save current maze to `maze_data.json`.
- **Load Maze:** Load saved maze from `maze_data.json`.

## Author

Juri Almarwani
