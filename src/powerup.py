import pygame
import random
from settings import *

class Powerup:
    def __init__(self, lane, powerup_type):
        self.lane = lane
        self.x = LANES[lane]
        self.y = -POWERUP_SIZE
        self.size = POWERUP_SIZE
        self.type = powerup_type
        self.rect = pygame.Rect(self.x - self.size // 2, self.y, self.size, self.size)

    def update(self, world_speed):
        self.y += world_speed
        self.rect.y = self.y

    def draw(self, screen):
        if self.type == "jetpack":
            pygame.draw.rect(screen, PURPLE, self.rect)
            # Draw jetpack flame
            flame_rect = pygame.Rect(self.rect.centerx - 5, self.rect.bottom, 10, 15)
            pygame.draw.rect(screen, (255, 100, 0), flame_rect)
        elif self.type == "magnet":
            pygame.draw.circle(screen, (255, 0, 255), self.rect.center, self.size // 2)
            # Draw magnet poles
            pygame.draw.arc(screen, RED, self.rect, 0, 3.14, 3)
            pygame.draw.arc(screen, BLUE, self.rect, 3.14, 6.28, 3)
        elif self.type == "multiplier":
            pygame.draw.rect(screen, GREEN, self.rect)
            # Draw "2x" text
            font = pygame.font.Font(None, 20)
            text = font.render("2X", True, BLACK)
            text_rect = text.get_rect(center=self.rect.center)
            screen.blit(text, text_rect)

        pygame.draw.rect(screen, BLACK, self.rect, 2)

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

class Coin:
    def __init__(self, lane):
        self.lane = lane
        self.x = LANES[lane]
        self.y = -COIN_SIZE
        self.size = COIN_SIZE
        self.rect = pygame.Rect(self.x - self.size // 2, self.y, self.size, self.size)
        self.rotation = 0

    def update(self, world_speed):
        self.y += world_speed
        self.rect.y = self.y
        self.rotation += 5  # Spinning animation

    def draw(self, screen):
        # Draw coin as yellow circle
        pygame.draw.circle(screen, YELLOW, self.rect.center, self.size // 2)
        pygame.draw.circle(screen, BLACK, self.rect.center, self.size // 2, 2)

        # Draw dollar sign
        font = pygame.font.Font(None, 16)
        text = font.render("$", True, BLACK)
        text_rect = text.get_rect(center=self.rect.center)
        screen.blit(text, text_rect)

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT

class PowerupManager:
    def __init__(self):
        self.powerups = []
        self.coins = []
        self.active_effects = {}

    def update(self, world_speed, player):
        # Spawn powerups
        if random.random() < POWERUP_SPAWN_RATE:
            lane = random.randint(0, 2)
            powerup_type = random.choice(["jetpack", "magnet", "multiplier"])
            self.powerups.append(Powerup(lane, powerup_type))

        # Spawn coins
        if random.random() < COIN_SPAWN_RATE:
            lane = random.randint(0, 2)
            self.coins.append(Coin(lane))

        # Update powerups
        for powerup in self.powerups[:]:
            powerup.update(world_speed)
            if powerup.is_off_screen():
                self.powerups.remove(powerup)

        # Update coins
        for coin in self.coins[:]:
            coin.update(world_speed)
            # Magnet effect
            if "magnet" in self.active_effects:
                dx = player.x - coin.x
                dy = player.y - coin.y
                distance = (dx**2 + dy**2)**0.5
                if distance < 100:  # Magnet range
                    coin.x += dx * 0.1
                    coin.y += dy * 0.1
                    coin.rect.centerx = coin.x
                    coin.rect.centery = coin.y

            if coin.is_off_screen():
                self.coins.remove(coin)

        # Update active effects
        for effect in list(self.active_effects.keys()):
            self.active_effects[effect] -= 1
            if self.active_effects[effect] <= 0:
                del self.active_effects[effect]

    def draw(self, screen):
        for powerup in self.powerups:
            powerup.draw(screen)
        for coin in self.coins:
            coin.draw(screen)

    def check_powerup_collision(self, player):
        collected = []
        for powerup in self.powerups:
            if player.rect.colliderect(powerup.rect):
                self.activate_powerup(powerup.type)
                collected.append(powerup)

        for powerup in collected:
            self.powerups.remove(powerup)

        return len(collected) > 0

    def check_coin_collision(self, player):
        collected = []
        for coin in self.coins:
            if player.rect.colliderect(coin.rect):
                collected.append(coin)

        for coin in collected:
            self.coins.remove(coin)

        return len(collected)

    def activate_powerup(self, powerup_type):
        if powerup_type == "jetpack":
            self.active_effects["jetpack"] = JETPACK_DURATION
        elif powerup_type == "magnet":
            self.active_effects["magnet"] = MAGNET_DURATION
        elif powerup_type == "multiplier":
            self.active_effects["multiplier"] = MULTIPLIER_DURATION
