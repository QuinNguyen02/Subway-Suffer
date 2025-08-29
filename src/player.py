import pygame
import math
from settings import *

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.lane = CENTER_LANE
        self.target_x = LANES[self.lane]

        # Movement states
        self.is_jumping = False
        self.is_sliding = False
        self.jump_vel = 0
        self.slide_timer = 0

        # Variable jump system
        self.is_charging_jump = False
        self.jump_charge_time = 0
        self.max_charge_time = 90  # 1.5 seconds at 60 FPS

        # Create player rect
        self.rect = pygame.Rect(self.x - self.width // 2, self.y - self.height, self.width, self.height)

        # Animation
        self.animation_frame = 0
        self.animation_speed = 0.2

    def update(self):
        # Update jump charging
        self.update_jump_charge()

        # Smooth lane switching
        if abs(self.x - self.target_x) > 5:
            if self.x < self.target_x:
                self.x += PLAYER_SPEED
            else:
                self.x -= PLAYER_SPEED
        else:
            self.x = self.target_x

        # Handle jumping with improved physics
        if self.is_jumping:
            self.y += self.jump_vel
            self.jump_vel += 0.8  # Reduced gravity for longer air time

            if self.y >= 400:  # Ground level
                self.y = 400
                self.is_jumping = False
                self.jump_vel = 0

        # Handle sliding
        if self.is_sliding:
            self.slide_timer -= 1
            if self.slide_timer <= 0:
                self.is_sliding = False
                self.height = PLAYER_HEIGHT

        # Update rect
        self.rect.centerx = self.x
        self.rect.bottom = self.y
        if self.is_sliding:
            self.rect.height = self.height // 2
        else:
            self.rect.height = self.height

        # Update animation
        self.animation_frame += self.animation_speed
        if self.animation_frame >= 4:
            self.animation_frame = 0

    def move_left(self):
        if self.lane > LEFT_LANE:
            self.lane -= 1
            self.target_x = LANES[self.lane]

    def move_right(self):
        if self.lane < RIGHT_LANE:
            self.lane += 1
            self.target_x = LANES[self.lane]

    def jump(self):
        if not self.is_jumping and not self.is_sliding:
            self.is_jumping = True
            self.jump_vel = -JUMP_SPEED

    def slide(self):
        if not self.is_jumping and not self.is_sliding:
            self.is_sliding = True
            self.slide_timer = SLIDE_DURATION
            self.height = PLAYER_HEIGHT // 2

    def start_jump_charge(self):
        """Start charging the jump when space key is pressed down"""
        if not self.is_jumping and not self.is_sliding:
            self.is_charging_jump = True
            self.jump_charge_time = 0

    def update_jump_charge(self):
        """Update jump charge while space key is held"""
        if self.is_charging_jump:
            self.jump_charge_time += 1
            # Cap at maximum charge time
            if self.jump_charge_time > self.max_charge_time:
                self.jump_charge_time = self.max_charge_time

    def execute_jump(self):
        """Execute the jump when space key is released"""
        if self.is_charging_jump and not self.is_jumping and not self.is_sliding:
            # Calculate jump power based on charge time
            charge_ratio = self.jump_charge_time / self.max_charge_time

            # Small jump for quick tap (0-15 frames), big jump for long hold (90+ frames)
            if self.jump_charge_time <= 15:  # Quick tap (0.25 seconds)
                jump_power = JUMP_SPEED * 0.7  # 70% power - clears 1 bus
            else:
                # Gradual increase from 70% to 130% power
                jump_power = JUMP_SPEED * (0.7 + (charge_ratio * 0.6))  # Up to 130% power

            self.is_jumping = True
            self.jump_vel = -jump_power

            # Reset charge
            self.is_charging_jump = False
            self.jump_charge_time = 0

    def cancel_jump_charge(self):
        """Cancel jump charge if needed"""
        self.is_charging_jump = False
        self.jump_charge_time = 0

    def draw(self, screen):
        # Draw player as a colored rectangle (can be replaced with sprites later)
        color = BLUE
        if self.is_jumping:
            color = GREEN
        elif self.is_sliding:
            color = RED
        elif self.is_charging_jump:
            # Change color based on charge level for visual feedback
            charge_ratio = self.jump_charge_time / self.max_charge_time
            if charge_ratio < 0.3:
                color = (100, 150, 255)  # Light blue for small charge
            else:
                color = (255, 200, 0)    # Orange for big charge

        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)

        # Draw charging indicator
        if self.is_charging_jump:
            charge_ratio = self.jump_charge_time / self.max_charge_time
            bar_width = 60
            bar_height = 8
            bar_x = self.rect.centerx - bar_width // 2
            bar_y = self.rect.top - 15

            # Background bar
            pygame.draw.rect(screen, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height))

            # Charge bar
            charge_width = int(bar_width * charge_ratio)
            bar_color = (255, 255, 0) if charge_ratio < 0.5 else (255, 100, 0)
            pygame.draw.rect(screen, bar_color, (bar_x, bar_y, charge_width, bar_height))

            # Border
            pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 2)

        # Draw eyes
        eye_size = 5
        eye_y = self.rect.top + 15
        pygame.draw.circle(screen, BLACK, (self.rect.centerx - 10, eye_y), eye_size)
        pygame.draw.circle(screen, BLACK, (self.rect.centerx + 10, eye_y), eye_size)
