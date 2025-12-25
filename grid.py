"""
Grid system for the pathfinding visualizer
"""

import pygame
from constants import *


class Cell:
    """Represents a single cell in the grid"""
    
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.state = EMPTY
        self.parent = None
        
    def get_color(self):
        """Returns the color based on cell state"""
        color_map = {
            EMPTY: WHITE,
            WALL: BLACK,
            START: GREEN,
            END: RED,
            VISITED: BLUE,
            PATH: PURPLE,
            FRONTIER: YELLOW
        }
        return color_map.get(self.state, WHITE)
    
    def reset(self, keep_walls=False):
        """Reset cell to empty state"""
        if keep_walls and self.state == WALL:
            return
        if self.state not in [START, END]:
            self.state = EMPTY
        self.parent = None


class Grid:
    """2D grid system for pathfinding"""
    
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [[Cell(row, col) for col in range(cols)] for row in range(rows)]
        self.start_pos = None
        self.end_pos = None
        
    def get_cell(self, row, col):
        """Get cell at given position"""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None
    
    def set_start(self, row, col):
        """Set start position"""
        if self.start_pos:
            old_row, old_col = self.start_pos
            if self.grid[old_row][old_col].state == START:
                self.grid[old_row][old_col].state = EMPTY
        
        cell = self.get_cell(row, col)
        if cell and cell.state != WALL:
            cell.state = START
            self.start_pos = (row, col)
            return True
        return False
    
    def set_end(self, row, col):
        """Set end position"""
        if self.end_pos:
            old_row, old_col = self.end_pos
            if self.grid[old_row][old_col].state == END:
                self.grid[old_row][old_col].state = EMPTY
        
        cell = self.get_cell(row, col)
        if cell and cell.state != WALL:
            cell.state = END
            self.end_pos = (row, col)
            return True
        return False
    
    def toggle_wall(self, row, col):
        """Toggle wall at given position"""
        cell = self.get_cell(row, col)
        if cell:
            if cell.state == EMPTY:
                cell.state = WALL
                return True
            elif cell.state == WALL:
                cell.state = EMPTY
                return True
        return False
    
    def get_neighbors(self, row, col, diagonal=False):
        """Get valid neighboring cells"""
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # 4-directional
        
        if diagonal:
            directions.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            cell = self.get_cell(new_row, new_col)
            if cell and cell.state != WALL:
                neighbors.append(cell)
        
        return neighbors
    
    def reset(self, keep_walls=False):
        """Reset grid to initial state"""
        for row in self.grid:
            for cell in row:
                cell.reset(keep_walls)
        
        if self.start_pos:
            self.grid[self.start_pos[0]][self.start_pos[1]].state = START
        if self.end_pos:
            self.grid[self.end_pos[0]][self.end_pos[1]].state = END
    
    def clear_path(self):
        """Clear path visualization but keep walls"""
        self.reset(keep_walls=True)
    
    def draw(self, screen):
        """Draw the grid on screen"""
        for row in self.grid:
            for cell in row:
                x = cell.col * CELL_SIZE
                y = cell.row * CELL_SIZE
                color = cell.get_color()
                
                pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))
                pygame.draw.rect(screen, GRAY, (x, y, CELL_SIZE, CELL_SIZE), GRID_LINE_WIDTH)

