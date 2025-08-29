import pygame
import random
from settings import *

class Obstacle:
    def __init__(self, lane, obstacle_type="train"):
        self.lane = lane
        self.x = LANES[lane]
        self.y = -OBSTACLE_HEIGHT
        self.width = OBSTACLE_WIDTH
        self.height = OBSTACLE_HEIGHT
        self.type = obstacle_type
        self.speed = WORLD_SPEED

        self.rect = pygame.Rect(self.x - self.width // 2, self.y, self.width, self.height)

    def update(self, world_speed):
        self.y += world_speed
        self.rect.y = self.y

    def draw(self, screen):
        if self.type == "train":
            # Draw train as red rectangle
            pygame.draw.rect(screen, RED, self.rect)
            pygame.draw.rect(screen, BLACK, self.rect, 3)

            # Add train details
            window_size = 15
            for i in range(2):
                for j in range(3):
                    window_x = self.rect.x + 10 + j * 20
                    window_y = self.rect.y + 10 + i * 25
                    pygame.draw.rect(screen, YELLOW, (window_x, window_y, window_size, window_size))

        elif self.type == "barrier":
            # Draw barrier as orange rectangle
            pygame.draw.rect(screen, (255, 165, 0), self.rect)
            pygame.draw.rect(screen, BLACK, self.rect, 3)

            # Add barrier stripes
            stripe_height = 5
            for i in range(0, self.height, stripe_height * 2):
                pygame.draw.rect(screen, YELLOW, (self.rect.x, self.rect.y + i, self.width, stripe_height))

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

class ObstacleManager:
    def __init__(self):
        self.obstacles = []
        self.spawn_timer = 0

    def update(self, world_speed):
        # Spawn new obstacles
        if random.random() < OBSTACLE_SPAWN_RATE:
            lane = random.randint(0, 2)
            obstacle_type = random.choice(["train", "barrier"])
            self.obstacles.append(Obstacle(lane, obstacle_type))

        # Update existing obstacles
        for obstacle in self.obstacles[:]:
            obstacle.update(world_speed)
            if obstacle.is_off_screen():
                self.obstacles.remove(obstacle)

    def draw(self, screen):
        for obstacle in self.obstacles:
            obstacle.draw(screen)

    def check_collision(self, player):
        player_rect = player.rect
        for obstacle in self.obstacles:
            if player_rect.colliderect(obstacle.rect):
                # Check if player can avoid collision
                if obstacle.type == "train" and player.is_jumping:
                    continue  # Player jumped over train
                elif obstacle.type == "barrier" and player.is_sliding:
                    continue  # Player slid under barrier
                else:
                    return True
        return False
