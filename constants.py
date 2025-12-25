"""
Constants and configuration for the Pathfinding Algorithm Visualizer
"""

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
PURPLE = (128, 0, 128)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (200, 200, 200)
ORANGE = (255, 165, 0)

# Grid configuration
GRID_WIDTH = 50
GRID_HEIGHT = 50
CELL_SIZE = 15
GRID_LINE_WIDTH = 1

# Window dimensions
WINDOW_WIDTH = GRID_WIDTH * CELL_SIZE + 300  # Extra space for UI panel
WINDOW_HEIGHT = GRID_HEIGHT * CELL_SIZE + 100

# UI Panel dimensions
PANEL_WIDTH = 280
PANEL_X = GRID_WIDTH * CELL_SIZE + 10

# Cell states
EMPTY = 0
WALL = 1
START = 2
END = 3
VISITED = 4
PATH = 5
FRONTIER = 6

# Algorithm types
BFS = "BFS"
DFS = "DFS"

# Animation speed (milliseconds between steps)
MIN_SPEED = 1
MAX_SPEED = 100
DEFAULT_SPEED = 10

