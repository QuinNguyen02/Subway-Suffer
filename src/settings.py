# Game settings and constants
import pygame

# Display settings
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 100, 200)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)

# Lane settings
LANE_WIDTH = SCREEN_WIDTH // 3
LANES = [LANE_WIDTH // 2, SCREEN_WIDTH // 2, SCREEN_WIDTH - LANE_WIDTH // 2]
LEFT_LANE = 0
CENTER_LANE = 1
RIGHT_LANE = 2

# Player settings
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 70
PLAYER_SPEED = 8
JUMP_HEIGHT = 200  # Increased from 150
JUMP_SPEED = 20    # Increased from 15
SLIDE_DURATION = 30

# World settings
WORLD_SPEED = 4.0  # Increased from 2.5
WORLD_ACCELERATION = 0.005  # Increased from 0.003
MAX_WORLD_SPEED = 20  # Increased from 15
SPEED_INCREASE_INTERVAL = 300

SPEED_MILESTONES = {
    0: 1.0,
    10: 1.5,  # Increased from 1.2
    30: 2.0,  # Increased from 1.5
    60: 2.8,  # Increased from 2.0
    120: 3.5, # Increased from 2.5
    300: 4.0  # Increased from 3.0
}

# Obstacle settings
OBSTACLE_SPAWN_RATE = 0.008
OBSTACLE_WIDTH = 60
OBSTACLE_HEIGHT = 80

# Powerup settings
POWERUP_SPAWN_RATE = 0.008
POWERUP_SIZE = 30
JETPACK_DURATION = 300
MAGNET_DURATION = 180
MULTIPLIER_DURATION = 240

# Coin settings
COIN_SPAWN_RATE = 0.015
COIN_SIZE = 20
COIN_VALUE = 10

# UI settings
FONT_SIZE = 36
SMALL_FONT_SIZE = 24

