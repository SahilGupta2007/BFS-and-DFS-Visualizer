"""
UI components for the pathfinding visualizer
"""

import pygame
from constants import *


class Button:
    """Simple button class"""
    
    def __init__(self, x, y, width, height, text, color=LIGHT_GRAY, text_color=BLACK):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hover_color = tuple(min(255, c + 30) for c in color)
        self.is_hovered = False
        self.font = pygame.font.Font(None, 24)
    
    def draw(self, screen):
        """Draw the button"""
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def check_hover(self, pos):
        """Check if mouse is hovering over button"""
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered
    
    def is_clicked(self, pos):
        """Check if button is clicked"""
        return self.rect.collidepoint(pos)


class UI:
    """Main UI manager"""
    
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.panel_x = PANEL_X
        self.panel_y = 10
        self.button_height = 35
        self.button_spacing = 10
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 20)
        
        # Create buttons
        self.buttons = []
        self._create_buttons()
    
    def _create_buttons(self):
        """Create all UI buttons"""
        y = self.panel_y + 20
        
        # Algorithm selection
        self.bfs_button = Button(self.panel_x, y, 130, self.button_height, "BFS", GREEN)
        self.dfs_button = Button(self.panel_x + 135, y, 130, self.button_height, "DFS", ORANGE)
        self.buttons.extend([self.bfs_button, self.dfs_button])
        y += self.button_height + self.button_spacing
        
        # Control buttons
        self.start_button = Button(self.panel_x, y, 130, self.button_height, "Start", GREEN)
        self.reset_button = Button(self.panel_x + 135, y, 130, self.button_height, "Reset", RED)
        self.buttons.extend([self.start_button, self.reset_button])
        y += self.button_height + self.button_spacing
        
        self.clear_button = Button(self.panel_x, y, 130, self.button_height, "Clear Path", BLUE)
        self.buttons.append(self.clear_button)
        y += self.button_height + self.button_spacing
        
        # Maze generation
        self.random_button = Button(self.panel_x, y, 130, self.button_height, "Random Maze", YELLOW)
        self.spiral_button = Button(self.panel_x + 135, y, 130, self.button_height, "Spiral", PURPLE)
        self.buttons.extend([self.random_button, self.spiral_button])
        y += self.button_height + self.button_spacing
        
        self.rooms_button = Button(self.panel_x, y, 130, self.button_height, "Rooms", ORANGE)
        self.clear_maze_button = Button(self.panel_x + 135, y, 130, self.button_height, "Clear All", RED)
        self.buttons.extend([self.rooms_button, self.clear_maze_button])
        y += self.button_height + self.button_spacing
        
        # Speed control
        self.speed_label_y = y + 10
        y += 30
        self.speed_down_button = Button(self.panel_x, y, 60, self.button_height, "-", GRAY)
        self.speed_up_button = Button(self.panel_x + 70, y, 60, self.button_height, "+", GRAY)
        self.speed_display_x = self.panel_x + 140
        self.speed_display_y = y + 5
        self.buttons.extend([self.speed_down_button, self.speed_up_button])
    
    def draw(self, screen, stats, current_algorithm, animation_speed, is_running):
        """Draw the UI panel"""
        # Draw panel background
        panel_rect = pygame.Rect(self.panel_x - 5, 0, PANEL_WIDTH, self.screen_height)
        pygame.draw.rect(screen, DARK_GRAY, panel_rect)
        pygame.draw.line(screen, BLACK, (self.panel_x - 5, 0), (self.panel_x - 5, self.screen_height), 3)
        
        # Draw buttons
        for button in self.buttons:
            button.draw(screen)
        
        # Draw statistics
        y = self.speed_display_y + self.button_height + 20
        self._draw_statistics(screen, stats, y)
        
        # Draw legend
        legend_y = y + 150
        self._draw_legend(screen, legend_y)
        
        # Draw speed display
        speed_text = f"Speed: {animation_speed}ms"
        speed_surface = self.small_font.render(speed_text, True, WHITE)
        screen.blit(speed_surface, (self.speed_display_x, self.speed_display_y))
        
        # Draw algorithm indicator
        algo_text = f"Algorithm: {current_algorithm}"
        algo_surface = self.font.render(algo_text, True, WHITE)
        screen.blit(algo_surface, (self.panel_x, 5))
        
        # Draw running status
        if is_running:
            status_text = "Running..."
            status_surface = self.small_font.render(status_text, True, GREEN)
            screen.blit(status_surface, (self.panel_x, self.screen_height - 30))
    
    def _draw_statistics(self, screen, stats, y):
        """Draw statistics panel"""
        title = self.font.render("Statistics", True, WHITE)
        screen.blit(title, (self.panel_x, y))
        y += 30
        
        stats_text = [
            f"Nodes Visited: {stats['visited']}",
            f"Path Length: {stats['path_length']}",
            f"Time: {stats['time']:.2f}s"
        ]
        
        for text in stats_text:
            surface = self.small_font.render(text, True, WHITE)
            screen.blit(surface, (self.panel_x + 10, y))
            y += 25
    
    def _draw_legend(self, screen, y):
        """Draw color legend"""
        title = self.font.render("Legend", True, WHITE)
        screen.blit(title, (self.panel_x, y))
        y += 30
        
        legend_items = [
            (WHITE, "Empty"),
            (BLACK, "Wall"),
            (GREEN, "Start"),
            (RED, "End"),
            (YELLOW, "Frontier"),
            (BLUE, "Visited"),
            (PURPLE, "Path")
        ]
        
        for color, label in legend_items:
            pygame.draw.rect(screen, color, (self.panel_x + 10, y, 20, 20))
            pygame.draw.rect(screen, GRAY, (self.panel_x + 10, y, 20, 20), 1)
            label_surface = self.small_font.render(label, True, WHITE)
            screen.blit(label_surface, (self.panel_x + 35, y + 2))
            y += 25
    
    def handle_mouse_move(self, pos):
        """Handle mouse movement for hover effects"""
        for button in self.buttons:
            button.check_hover(pos)
    
    def handle_click(self, pos):
        """Handle button clicks"""
        if self.bfs_button.is_clicked(pos):
            return "BFS"
        elif self.dfs_button.is_clicked(pos):
            return "DFS"
        elif self.start_button.is_clicked(pos):
            return "START"
        elif self.reset_button.is_clicked(pos):
            return "RESET"
        elif self.clear_button.is_clicked(pos):
            return "CLEAR"
        elif self.random_button.is_clicked(pos):
            return "RANDOM"
        elif self.spiral_button.is_clicked(pos):
            return "SPIRAL"
        elif self.rooms_button.is_clicked(pos):
            return "ROOMS"
        elif self.clear_maze_button.is_clicked(pos):
            return "CLEAR_ALL"
        elif self.speed_down_button.is_clicked(pos):
            return "SPEED_DOWN"
        elif self.speed_up_button.is_clicked(pos):
            return "SPEED_UP"
        return None


