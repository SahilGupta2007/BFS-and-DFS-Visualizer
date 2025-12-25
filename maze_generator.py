"""
Maze generation utilities
"""

import random
from constants import *


class MazeGenerator:
    """Generate different types of mazes"""
    
    def __init__(self, grid):
        self.grid = grid
    
    def random_obstacles(self, density=0.3):
        """Generate random obstacles with given density"""
        self.grid.reset(keep_walls=False)
        
        total_cells = self.grid.rows * self.grid.cols
        num_walls = int(total_cells * density)
        
        # Exclude start and end positions
        available_positions = []
        for row in range(self.grid.rows):
            for col in range(self.grid.cols):
                if self.grid.start_pos and (row, col) == self.grid.start_pos:
                    continue
                if self.grid.end_pos and (row, col) == self.grid.end_pos:
                    continue
                available_positions.append((row, col))
        
        # Randomly place walls
        wall_positions = random.sample(available_positions, min(num_walls, len(available_positions)))
        
        for row, col in wall_positions:
            self.grid.grid[row][col].state = WALL
    
    def spiral_maze(self):
        """Generate a spiral maze pattern"""
        self.grid.reset(keep_walls=False)
        
        rows, cols = self.grid.rows, self.grid.cols
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        dir_idx = 0
        
        row, col = 0, 0
        visited = set()
        
        while len(visited) < rows * cols * 0.3:  # Fill ~30% with walls
            if (row, col) not in visited:
                if self.grid.start_pos and (row, col) == self.grid.start_pos:
                    pass
                elif self.grid.end_pos and (row, col) == self.grid.end_pos:
                    pass
                else:
                    self.grid.grid[row][col].state = WALL
                    visited.add((row, col))
            
            dr, dc = directions[dir_idx]
            new_row, new_col = row + dr, col + dc
            
            if (new_row < 0 or new_row >= rows or 
                new_col < 0 or new_col >= cols or 
                (new_row, new_col) in visited):
                dir_idx = (dir_idx + 1) % 4
                dr, dc = directions[dir_idx]
                new_row, new_col = row + dr, col + dc
            
            row, col = new_row, new_col
    
    def rooms_and_corridors(self, num_rooms=5):
        """Generate a maze with rooms and corridors"""
        self.grid.reset(keep_walls=False)
        
        rows, cols = self.grid.rows, self.grid.cols
        
        # Create outer walls
        for row in range(rows):
            self.grid.grid[row][0].state = WALL
            self.grid.grid[row][cols-1].state = WALL
        for col in range(cols):
            self.grid.grid[0][col].state = WALL
            self.grid.grid[rows-1][col].state = WALL
        
        # Create rooms
        room_size = min(rows, cols) // (num_rooms + 1)
        rooms = []
        
        for i in range(num_rooms):
            room_row = random.randint(2, rows - room_size - 2)
            room_col = random.randint(2, cols - room_size - 2)
            rooms.append((room_row, room_col))
            
            # Create room walls (hollow rectangle)
            for r in range(room_row, min(room_row + room_size, rows - 1)):
                for c in range(room_col, min(room_col + room_size, cols - 1)):
                    if (r == room_row or r == room_row + room_size - 1 or
                        c == room_col or c == room_col + room_size - 1):
                        if self.grid.start_pos and (r, c) == self.grid.start_pos:
                            continue
                        if self.grid.end_pos and (r, c) == self.grid.end_pos:
                            continue
                        self.grid.grid[r][c].state = WALL
    
    def clear_all(self):
        """Clear all walls"""
        self.grid.reset(keep_walls=False)

