# Pathfinding Algorithm Visualizer

A comprehensive educational tool built with Pygame that demonstrates pathfinding algorithms through interactive visual representation. Users can create custom mazes, place obstacles, and watch algorithms like BFS and DFS solve pathfinding problems in real-time with step-by-step visualization.

## Features

- **Interactive Grid System**: Click and drag to create walls and obstacles
- **Multiple Algorithms**: Visualize BFS (Breadth-First Search) and DFS (Depth-First Search)
- **Maze Generation**: Generate random mazes, spiral patterns, and rooms with corridors
- **Real-time Visualization**: Watch algorithms explore the grid step-by-step
- **Statistics Dashboard**: Track nodes visited, path length, and execution time
- **Customizable Speed**: Adjust animation speed for better understanding
- **Color-coded Visualization**: Different colors for each cell state

## Installation

1. Make sure you have Python 3.8 or higher installed
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the visualizer:

```bash
python main.py
```

### Mouse Controls

- **Left Click**: Toggle walls/obstacles
- **Left Click + Drag**: Draw walls continuously
- **S + Click**: Set start position
- **E + Click**: Set end position

### Keyboard Shortcuts

- **Space**: Start/Pause visualization
- **R**: Reset grid
- **C**: Clear path (keep walls)
- **1**: Switch to BFS algorithm
- **2**: Switch to DFS algorithm
- **+/-**: Adjust animation speed

### UI Buttons

- **BFS/DFS**: Select algorithm
- **Start**: Begin pathfinding
- **Reset**: Clear everything
- **Clear Path**: Remove path visualization
- **Random Maze**: Generate random obstacles
- **Spiral**: Create spiral maze pattern
- **Rooms**: Generate rooms and corridors
- **Clear All**: Remove all walls
- **+/-**: Adjust animation speed

## Color Legend

- **White**: Empty/Unexplored cells
- **Black**: Walls/Obstacles
- **Green**: Start point
- **Red**: End point
- **Yellow**: Frontier/Open set (cells being considered)
- **Blue**: Visited/Closed set (cells already explored)
- **Purple**: Final path from start to end

## Project Structure

```
.
├── main.py              # Main application entry point
├── grid.py              # Grid system and cell management
├── algorithms.py        # BFS and DFS implementations
├── ui.py                # User interface components
├── maze_generator.py    # Maze generation utilities
├── constants.py         # Configuration and constants
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Algorithms

### BFS (Breadth-First Search)
- Explores nodes level by level
- Guarantees shortest path (in unweighted graphs)
- Uses a queue data structure
- Explores all neighbors before moving deeper

### DFS (Depth-First Search)
- Explores nodes as deep as possible before backtracking
- Uses a stack data structure
- May not find the shortest path
- More memory efficient for deep paths

## Technical Details

- **Framework**: Pygame 2.0+
- **Python Version**: 3.8+
- **Grid Size**: 50x50 cells (configurable in `constants.py`)
- **Cell Size**: 15x15 pixels
- **Data Structures**: deque (BFS), list/stack (DFS), sets for visited nodes

## Customization

You can modify the following in `constants.py`:

- `GRID_WIDTH` and `GRID_HEIGHT`: Change grid dimensions
- `CELL_SIZE`: Adjust cell pixel size
- `DEFAULT_SPEED`: Change default animation speed
- Colors: Modify color constants

## Educational Value

This visualizer helps users understand:
- How pathfinding algorithms work internally
- The difference between BFS and DFS
- How algorithms explore and make decisions
- The trade-offs between different approaches
- Data structures used in pathfinding (queues, stacks)

## License

This project is open source and available for educational purposes.


