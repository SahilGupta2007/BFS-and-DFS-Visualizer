"""
Main entry point for Pathfinding Algorithm Visualizer
"""

import pygame
import time
from constants import *
from grid import Grid
from algorithms import BFS, DFS
from ui import UI
from maze_generator import MazeGenerator


class PathfindingVisualizer:
    """Main application class"""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Pathfinding Algorithm Visualizer")
        self.clock = pygame.time.Clock()
        
        # Initialize components
        self.grid = Grid(GRID_HEIGHT, GRID_WIDTH)
        self.ui = UI(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.maze_generator = MazeGenerator(self.grid)
        
        # Algorithm state
        self.current_algorithm = BFS
        self.algorithm_instance = None
        self.algorithm_generator = None
        self.is_running = False
        self.is_paused = False
        
        # Animation settings
        self.animation_speed = DEFAULT_SPEED
        self.last_update_time = 0
        self.algorithm_start_time = 0
        
        # Statistics
        self.stats = {
            'visited': 0,
            'path_length': 0,
            'time': 0.0
        }
        
        # Mouse state
        self.mouse_drawing = False
        self.drawing_wall = False
        
        # Set default start and end positions
        self.grid.set_start(5, 5)
        self.grid.set_end(GRID_HEIGHT - 5, GRID_WIDTH - 5)
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    self._handle_mouse_down(event.pos)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.mouse_drawing = False
            
            elif event.type == pygame.MOUSEMOTION:
                self.ui.handle_mouse_move(event.pos)
                if self.mouse_drawing:
                    self._handle_mouse_drag(event.pos)
            
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)
        
        return True
    
    def _handle_mouse_down(self, pos):
        """Handle mouse button down"""
        # Check if clicking on UI
        if pos[0] >= PANEL_X:
            action = self.ui.handle_click(pos)
            if action:
                self._handle_ui_action(action)
            return
        
        # Handle grid clicks
        col = pos[0] // CELL_SIZE
        row = pos[1] // CELL_SIZE
        
        if 0 <= row < self.grid.rows and 0 <= col < self.grid.cols:
            cell = self.grid.get_cell(row, col)
            
            if pygame.key.get_pressed()[pygame.K_s]:  # Set start
                self.grid.set_start(row, col)
            elif pygame.key.get_pressed()[pygame.K_e]:  # Set end
                self.grid.set_end(row, col)
            else:  # Toggle wall
                self.mouse_drawing = True
                self.drawing_wall = cell.state != WALL
                self.grid.toggle_wall(row, col)
    
    def _handle_mouse_drag(self, pos):
        """Handle mouse drag"""
        col = pos[0] // CELL_SIZE
        row = pos[1] // CELL_SIZE
        
        if 0 <= row < self.grid.rows and 0 <= col < self.grid.cols:
            cell = self.grid.get_cell(row, col)
            if cell and cell.state not in [START, END]:
                if self.drawing_wall:
                    cell.state = WALL
                else:
                    cell.state = EMPTY
    
    def _handle_keydown(self, key):
        """Handle keyboard input"""
        if key == pygame.K_SPACE:
            if self.is_running:
                self.is_paused = not self.is_paused
            else:
                self.start_algorithm()
        
        elif key == pygame.K_r:
            self.reset_grid()
        
        elif key == pygame.K_c:
            self.clear_path()
        
        elif key == pygame.K_1:
            self.current_algorithm = BFS
            self._update_algorithm()
        
        elif key == pygame.K_2:
            self.current_algorithm = DFS
            self._update_algorithm()
        
        elif key == pygame.K_PLUS or key == pygame.K_EQUALS:
            self.animation_speed = max(MIN_SPEED, self.animation_speed - 5)
        
        elif key == pygame.K_MINUS:
            self.animation_speed = min(MAX_SPEED, self.animation_speed + 5)
    
    def _handle_ui_action(self, action):
        """Handle UI button actions"""
        if action == "BFS":
            self.current_algorithm = BFS
            self._update_algorithm()
        
        elif action == "DFS":
            self.current_algorithm = DFS
            self._update_algorithm()
        
        elif action == "START":
            if not self.is_running:
                self.start_algorithm()
            else:
                self.is_paused = not self.is_paused
        
        elif action == "RESET":
            self.reset_grid()
        
        elif action == "CLEAR":
            self.clear_path()
        
        elif action == "RANDOM":
            self.maze_generator.random_obstacles(0.3)
        
        elif action == "SPIRAL":
            self.maze_generator.spiral_maze()
        
        elif action == "ROOMS":
            self.maze_generator.rooms_and_corridors(5)
        
        elif action == "CLEAR_ALL":
            self.maze_generator.clear_all()
        
        elif action == "SPEED_DOWN":
            self.animation_speed = min(MAX_SPEED, self.animation_speed + 5)
        
        elif action == "SPEED_UP":
            self.animation_speed = max(MIN_SPEED, self.animation_speed - 5)
    
    def _update_algorithm(self):
        """Update algorithm instance"""
        if self.current_algorithm == BFS:
            self.algorithm_instance = BFS(self.grid)
        else:
            self.algorithm_instance = DFS(self.grid)
    
    def start_algorithm(self):
        """Start pathfinding algorithm"""
        if not self.grid.start_pos or not self.grid.end_pos:
            return
        
        self.grid.clear_path()
        self._update_algorithm()
        self.algorithm_generator = self.algorithm_instance.solve_step_by_step()
        self.is_running = True
        self.is_paused = False
        self.stats['time'] = 0.0
        self.algorithm_start_time = time.time()
        self.last_update_time = time.time()
    
    def reset_grid(self):
        """Reset grid to initial state"""
        self.is_running = False
        self.is_paused = False
        self.algorithm_generator = None
        self.grid.reset(keep_walls=False)
        self.stats = {'visited': 0, 'path_length': 0, 'time': 0.0}
        
        # Restore default start and end if they were cleared
        if not self.grid.start_pos:
            self.grid.set_start(5, 5)
        if not self.grid.end_pos:
            self.grid.set_end(GRID_HEIGHT - 5, GRID_WIDTH - 5)
    
    def clear_path(self):
        """Clear path visualization"""
        self.is_running = False
        self.is_paused = False
        self.algorithm_generator = None
        self.grid.clear_path()
        self.stats = {'visited': 0, 'path_length': 0, 'time': 0.0}
    
    def update(self):
        """Update game state"""
        if self.is_running and not self.is_paused:
            current_time = time.time()
            
            # Update statistics
            if self.algorithm_instance:
                self.stats['visited'] = self.algorithm_instance.visited_count
                self.stats['path_length'] = self.algorithm_instance.path_length
                self.stats['time'] = current_time - self.algorithm_start_time
            
            # Animate algorithm
            if self.algorithm_generator:
                if current_time - self.last_update_time >= self.animation_speed / 1000.0:
                    try:
                        next(self.algorithm_generator)
                        self.last_update_time = current_time
                    except StopIteration:
                        self.is_running = False
                        self.algorithm_generator = None
                        # Final time update
                        if self.algorithm_instance:
                            self.stats['time'] = time.time() - self.algorithm_start_time
    
    def draw(self):
        """Draw everything"""
        self.screen.fill(WHITE)
        
        # Draw grid
        self.grid.draw(self.screen)
        
        # Draw UI
        self.ui.draw(
            self.screen,
            self.stats,
            self.current_algorithm,
            self.animation_speed,
            self.is_running and not self.is_paused
        )
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        running = True
        
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()


def main():
    """Entry point"""
    app = PathfindingVisualizer()
    app.run()


if __name__ == "__main__":
    main()

