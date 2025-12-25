"""
Pathfinding algorithms: BFS and DFS
"""

from collections import deque
from constants import *


class PathfindingAlgorithm:
    """Base class for pathfinding algorithms"""
    
    def __init__(self, grid):
        self.grid = grid
        self.visited_count = 0
        self.path_length = 0
        self.found_path = False
        
    def reconstruct_path(self, end_cell):
        """Reconstruct path from end to start"""
        path = []
        current = end_cell
        
        while current is not None:
            path.append(current)
            current = current.parent
        
        path.reverse()
        return path
    
    def reset_stats(self):
        """Reset algorithm statistics"""
        self.visited_count = 0
        self.path_length = 0
        self.found_path = False


class BFS(PathfindingAlgorithm):
    """Breadth-First Search algorithm"""
    
    def __init__(self, grid):
        super().__init__(grid)
        self.name = "BFS"
    
    def solve(self):
        """Solve pathfinding using BFS"""
        self.reset_stats()
        
        if not self.grid.start_pos or not self.grid.end_pos:
            return []
        
        start_row, start_col = self.grid.start_pos
        end_row, end_col = self.grid.end_pos
        
        start_cell = self.grid.get_cell(start_row, start_col)
        end_cell = self.grid.get_cell(end_row, end_col)
        
        queue = deque([start_cell])
        visited = set()
        visited.add((start_row, start_col))
        
        while queue:
            current = queue.popleft()
            
            if current.state == END:
                self.found_path = True
                path = self.reconstruct_path(current)
                self.path_length = len(path) - 1
                return path
            
            if current.state not in [START, END]:
                current.state = VISITED
                self.visited_count += 1
            
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                pos = (neighbor.row, neighbor.col)
                if pos not in visited:
                    visited.add(pos)
                    neighbor.parent = current
                    
                    if neighbor.state == EMPTY:
                        neighbor.state = FRONTIER
                    
                    queue.append(neighbor)
            
            yield current  # Yield for visualization
        
        return []
    
    def solve_step_by_step(self):
        """Generator for step-by-step visualization"""
        if not self.grid.start_pos or not self.grid.end_pos:
            return
        
        start_row, start_col = self.grid.start_pos
        end_row, end_col = self.grid.end_pos
        
        start_cell = self.grid.get_cell(start_row, start_col)
        end_cell = self.grid.get_cell(end_row, end_col)
        
        queue = deque([start_cell])
        visited = set()
        visited.add((start_row, start_col))
        
        while queue:
            current = queue.popleft()
            
            if current.state == END:
                self.found_path = True
                path = self.reconstruct_path(current)
                self.path_length = len(path) - 1
                
                # Mark path
                for cell in path:
                    if cell.state not in [START, END]:
                        cell.state = PATH
                    yield cell
                return
            
            if current.state not in [START, END]:
                current.state = VISITED
                self.visited_count += 1
            
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                pos = (neighbor.row, neighbor.col)
                if pos not in visited:
                    visited.add(pos)
                    neighbor.parent = current
                    
                    if neighbor.state == EMPTY:
                        neighbor.state = FRONTIER
                    
                    queue.append(neighbor)
            
            yield current


class DFS(PathfindingAlgorithm):
    """Depth-First Search algorithm"""
    
    def __init__(self, grid):
        super().__init__(grid)
        self.name = "DFS"
    
    def solve(self):
        """Solve pathfinding using DFS"""
        self.reset_stats()
        
        if not self.grid.start_pos or not self.grid.end_pos:
            return []
        
        start_row, start_col = self.grid.start_pos
        end_row, end_col = self.grid.end_pos
        
        start_cell = self.grid.get_cell(start_row, start_col)
        end_cell = self.grid.get_cell(end_row, end_col)
        
        stack = [start_cell]
        visited = set()
        visited.add((start_row, start_col))
        
        while stack:
            current = stack.pop()
            
            if current.state == END:
                self.found_path = True
                path = self.reconstruct_path(current)
                self.path_length = len(path) - 1
                return path
            
            if current.state not in [START, END]:
                current.state = VISITED
                self.visited_count += 1
            
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                pos = (neighbor.row, neighbor.col)
                if pos not in visited:
                    visited.add(pos)
                    neighbor.parent = current
                    
                    if neighbor.state == EMPTY:
                        neighbor.state = FRONTIER
                    
                    stack.append(neighbor)
            
            yield current  # Yield for visualization
        
        return []
    
    def solve_step_by_step(self):
        """Generator for step-by-step visualization"""
        if not self.grid.start_pos or not self.grid.end_pos:
            return
        
        start_row, start_col = self.grid.start_pos
        end_row, end_col = self.grid.end_pos
        
        start_cell = self.grid.get_cell(start_row, start_col)
        end_cell = self.grid.get_cell(end_row, end_col)
        
        stack = [start_cell]
        visited = set()
        visited.add((start_row, start_col))
        
        while stack:
            current = stack.pop()
            
            if current.state == END:
                self.found_path = True
                path = self.reconstruct_path(current)
                self.path_length = len(path) - 1
                
                # Mark path
                for cell in path:
                    if cell.state not in [START, END]:
                        cell.state = PATH
                    yield cell
                return
            
            if current.state not in [START, END]:
                current.state = VISITED
                self.visited_count += 1
            
            neighbors = self.grid.get_neighbors(current.row, current.col)
            
            for neighbor in neighbors:
                pos = (neighbor.row, neighbor.col)
                if pos not in visited:
                    visited.add(pos)
                    neighbor.parent = current
                    
                    if neighbor.state == EMPTY:
                        neighbor.state = FRONTIER
                    
                    stack.append(neighbor)
            
            yield current

