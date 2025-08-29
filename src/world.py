import pygame
import random
from settings import *

class World:
    def __init__(self):
        self.base_speed = WORLD_SPEED
        self.speed = WORLD_SPEED
        self.track_offset = 0
        self.background_elements = []
        self.game_time = 0  # Track game time in frames
        self.generate_background()

    def generate_background(self):
        # Generate track lines and background elements
        for y in range(-100, SCREEN_HEIGHT + 200, 50):
            # Track ties (railroad sleepers)
            self.background_elements.append({
                'type': 'track_tie',
                'x': 0,
                'y': y,
                'width': SCREEN_WIDTH,
                'height': 10
            })

    def update(self):
        # Update game time
        self.game_time += 1

        # Calculate speed based on time milestones
        current_seconds = self.game_time // FPS
        speed_multiplier = 1.0

        # Find the appropriate speed multiplier based on time
        for time_threshold, multiplier in SPEED_MILESTONES.items():
            if current_seconds >= time_threshold:
                speed_multiplier = multiplier

        # Apply speed multiplier to base speed
        target_speed = self.base_speed * speed_multiplier

        # Gradually increase world speed (smooth transition)
        if self.speed < target_speed:
            self.speed += WORLD_ACCELERATION * 3  # Faster catch-up to target
        elif self.speed > target_speed:
            self.speed = target_speed

        # Cap at maximum speed
        if self.speed > MAX_WORLD_SPEED:
            self.speed = MAX_WORLD_SPEED

        # Update track offset for scrolling effect
        self.track_offset += self.speed
        if self.track_offset >= 50:
            self.track_offset = 0

        # Move background elements
        for element in self.background_elements:
            element['y'] += self.speed

        # Remove off-screen elements and add new ones
        self.background_elements = [e for e in self.background_elements if e['y'] < SCREEN_HEIGHT + 100]

        # Add new elements at the top
        while len(self.background_elements) < 20:
            y = min([e['y'] for e in self.background_elements]) - 50 if self.background_elements else -50
            self.background_elements.append({
                'type': 'track_tie',
                'x': 0,
                'y': y,
                'width': SCREEN_WIDTH,
                'height': 10
            })

    def draw(self, screen):
        # Fill background with green (grass)
        screen.fill((34, 139, 34))  # Forest green

        # Draw lanes (railroad tracks)
        for i, lane_x in enumerate(LANES):
            # Draw rails
            rail_width = 8
            pygame.draw.rect(screen, (139, 69, 19),
                           (lane_x - LANE_WIDTH//2 + 20, 0, rail_width, SCREEN_HEIGHT))  # Left rail
            pygame.draw.rect(screen, (139, 69, 19),
                           (lane_x + LANE_WIDTH//2 - 28, 0, rail_width, SCREEN_HEIGHT))  # Right rail

        # Draw background elements (track ties)
        for element in self.background_elements:
            if element['type'] == 'track_tie':
                # Draw wooden railroad ties
                pygame.draw.rect(screen, (101, 67, 33),
                               (element['x'], element['y'], element['width'], element['height']))

        # Draw lane dividers (visual guides)
        for i in range(1, len(LANES)):
            x = (LANES[i-1] + LANES[i]) // 2
            pygame.draw.line(screen, WHITE, (x, 0), (x, SCREEN_HEIGHT), 2)
