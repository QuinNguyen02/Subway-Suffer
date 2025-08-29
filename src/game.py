import pygame
import sys
from settings import *
from player import Player
from obstacle import ObstacleManager
from powerup import PowerupManager
from world import World
from ui import UI

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Subway Surfers Clone")
        self.clock = pygame.time.Clock()

        # Game state
        self.state = "menu"  # menu, playing, paused, game_over
        self.score = 0
        self.coins_collected = 0
        self.distance_traveled = 0

        # Initialize game components
        self.player = Player(LANES[CENTER_LANE], 400)
        self.world = World()
        self.obstacle_manager = ObstacleManager()
        self.powerup_manager = PowerupManager()
        self.ui = UI()

        # Game loop control
        self.running = True

    def reset_game(self):
        """Reset game to initial state"""
        self.score = 0
        self.coins_collected = 0
        self.distance_traveled = 0

        self.player = Player(LANES[CENTER_LANE], 400)
        self.world = World()
        self.obstacle_manager = ObstacleManager()
        self.powerup_manager = PowerupManager()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    if self.ui.handle_click(event.pos):
                        pass  # UI handled the click

            elif event.type == pygame.KEYDOWN:
                # Handle help dialog navigation first
                if self.ui.handle_help_navigation(event.key):
                    continue

                # Close help dialog with ESC or any other key
                if self.ui.show_help:
                    if event.key == pygame.K_ESCAPE:
                        self.ui.show_help = False
                        self.ui.help_page = 0
                    continue

                if self.state == "menu":
                    if event.key == pygame.K_SPACE:
                        self.state = "playing"
                        self.reset_game()
                    elif event.key == pygame.K_q:
                        self.running = False

                elif self.state == "playing":
                    if event.key == pygame.K_ESCAPE:
                        self.running = False  # ESC now quits instead of pause
                    elif event.key in [pygame.K_a, pygame.K_LEFT]:
                        self.player.move_left()
                    elif event.key in [pygame.K_d, pygame.K_RIGHT]:
                        self.player.move_right()
                    elif event.key in [pygame.K_w, pygame.K_UP]:
                        self.player.jump()  # Keep old jump for W/UP keys
                    elif event.key == pygame.K_SPACE:
                        self.player.start_jump_charge()  # Start charging jump
                    elif event.key in [pygame.K_s, pygame.K_DOWN]:
                        self.player.slide()
                    elif event.key == pygame.K_p:  # P for pause instead
                        self.state = "paused"

                elif self.state == "paused":
                    if event.key == pygame.K_p:  # P to resume
                        self.state = "playing"
                    elif event.key == pygame.K_m:
                        self.state = "menu"
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False  # ESC quits from pause too

                elif self.state == "game_over":
                    if event.key == pygame.K_r:
                        self.state = "playing"
                        self.reset_game()
                    elif event.key == pygame.K_m:
                        self.state = "menu"
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False  # ESC quits from game over

            elif event.type == pygame.KEYUP:
                # Handle key releases for variable jump
                if self.state == "playing":
                    if event.key == pygame.K_SPACE:
                        self.player.execute_jump()  # Execute jump when space is released

    def update_game(self):
        if self.state != "playing":
            return

        # Update world and get current speed
        self.world.update()
        world_speed = self.world.speed

        # Handle jetpack effect
        if "jetpack" in self.powerup_manager.active_effects:
            self.player.y = max(200, self.player.y - 3)  # Float in air
            self.player.is_jumping = True

        # Update player
        self.player.update()

        # Update obstacles
        self.obstacle_manager.update(world_speed)

        # Update powerups
        self.powerup_manager.update(world_speed, self.player)

        # Check collisions
        if self.obstacle_manager.check_collision(self.player):
            if "jetpack" not in self.powerup_manager.active_effects:
                self.state = "game_over"
                return

        # Check powerup collection
        if self.powerup_manager.check_powerup_collision(self.player):
            # Play sound effect here if available
            pass

        # Check coin collection
        coins_collected = self.powerup_manager.check_coin_collision(self.player)
        if coins_collected > 0:
            multiplier = 2 if "multiplier" in self.powerup_manager.active_effects else 1
            self.coins_collected += coins_collected * multiplier
            self.score += coins_collected * COIN_VALUE * multiplier

        # Update score based on distance
        self.distance_traveled += world_speed
        self.score += int(world_speed)  # Points for distance traveled

    def draw(self):
        if self.state == "menu":
            self.ui.draw_start_menu(self.screen)

        elif self.state == "playing":
            # Draw game world
            self.world.draw(self.screen)
            self.obstacle_manager.draw(self.screen)
            self.powerup_manager.draw(self.screen)
            self.player.draw(self.screen)

            # Draw UI
            self.ui.draw_game_ui(self.screen, self.score, self.coins_collected,
                               self.powerup_manager.active_effects,
                               self.world.game_time, self.world.speed)

        elif self.state == "paused":
            # Draw game world (frozen)
            self.world.draw(self.screen)
            self.obstacle_manager.draw(self.screen)
            self.powerup_manager.draw(self.screen)
            self.player.draw(self.screen)

            # Draw pause overlay
            self.ui.draw_pause_menu(self.screen)

        elif self.state == "game_over":
            # Draw final game state
            self.world.draw(self.screen)
            self.obstacle_manager.draw(self.screen)
            self.powerup_manager.draw(self.screen)
            self.player.draw(self.screen)

            # Draw game over overlay
            self.ui.draw_game_over(self.screen, self.score, self.coins_collected)

        pygame.display.flip()

    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update_game()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
