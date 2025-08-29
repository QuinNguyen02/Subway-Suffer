import pygame
from settings import *

class UI:
    def __init__(self):
        pygame.font.init()
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.small_font = pygame.font.Font(None, SMALL_FONT_SIZE)
        self.show_help = False
        self.help_page = 0  # Current help dialog page
        self.max_help_pages = 3  # Total number of help pages

        # Help button (info icon in top right)
        self.help_button = pygame.Rect(SCREEN_WIDTH - 60, 10, 40, 40)

    def draw_game_ui(self, screen, score, coins, active_effects, game_time=0, current_speed=0):
        # Left side - Game stats (more spaced out)
        score_text = self.font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (20, 20))

        coin_text = self.font.render(f"Coins: {coins}", True, YELLOW)
        screen.blit(coin_text, (20, 60))

        # Time and speed info
        time_seconds = game_time // 60
        time_text = self.small_font.render(f"Time: {time_seconds}s", True, WHITE)
        screen.blit(time_text, (20, 100))

        speed_level = f"Speed: {current_speed:.1f}"
        speed_text = self.small_font.render(speed_level, True, WHITE)
        screen.blit(speed_text, (20, 125))

        # Speed milestone countdown
        next_milestone_time = None
        for milestone_time in sorted(SPEED_MILESTONES.keys()):
            if time_seconds < milestone_time:
                next_milestone_time = milestone_time
                break

        if next_milestone_time:
            milestone_text = self.small_font.render(f"Speed up in: {next_milestone_time - time_seconds}s", True, GREEN)
            screen.blit(milestone_text, (20, 150))

        # Right side - Active effects only
        y_offset = 20

        if active_effects:
            effects_title = self.small_font.render("ACTIVE EFFECTS:", True, WHITE)
            screen.blit(effects_title, (SCREEN_WIDTH - 200, y_offset))
            y_offset += 30

        for effect, duration in active_effects.items():
            effect_text = self.small_font.render(f"{effect.upper()}: {duration//60 + 1}s", True, GREEN)
            screen.blit(effect_text, (SCREEN_WIDTH - 200, y_offset))
            y_offset += 25

        # Draw help button
        self.draw_help_button(screen)

        # Draw help dialog if active
        if self.show_help:
            self.draw_help_dialog(screen)

    def draw_start_menu(self, screen):
        # Background
        screen.fill(BLACK)

        # Title
        title = self.font.render("SUBWAY SURFERS", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//4))
        screen.blit(title, title_rect)

        # Subtitle
        subtitle = self.small_font.render("Endless Runner Game", True, WHITE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//4 + 50))
        screen.blit(subtitle, subtitle_rect)

        # Instructions
        start_text = self.font.render("Press SPACE to Start", True, GREEN)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        screen.blit(start_text, start_rect)

        quit_text = self.font.render("Press ESC to Quit", True, RED)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50))
        screen.blit(quit_text, quit_rect)

        # Help instruction
        help_text = self.small_font.render("Click the ? button for controls and help", True, BLUE)
        help_rect = help_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 100))
        screen.blit(help_text, help_rect)

        # Draw help button on menu too
        self.draw_help_button(screen)

        # Draw help dialog if active
        if self.show_help:
            self.draw_help_dialog(screen)

    def draw_game_over(self, screen, final_score, coins_collected):
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Game Over title
        game_over_text = self.font.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
        screen.blit(game_over_text, game_over_rect)

        # Final score
        score_text = self.font.render(f"Final Score: {final_score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 20))
        screen.blit(score_text, score_rect)

        # Coins collected
        coins_text = self.font.render(f"Coins Collected: {coins_collected}", True, YELLOW)
        coins_rect = coins_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
        screen.blit(coins_text, coins_rect)

        # Restart options
        restart_text = self.font.render("Press R to Restart", True, GREEN)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT*2//3))
        screen.blit(restart_text, restart_rect)

        menu_text = self.font.render("Press M for Main Menu", True, BLUE)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT*2//3 + 40))
        screen.blit(menu_text, menu_rect)

    def draw_pause_menu(self, screen):
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Pause title
        pause_text = self.font.render("PAUSED", True, WHITE)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        screen.blit(pause_text, pause_rect)

        # Resume instruction
        resume_text = self.font.render("Press P to Resume", True, GREEN)
        resume_rect = resume_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        screen.blit(resume_text, resume_rect)

        # Menu and quit options
        menu_text = self.font.render("Press M for Main Menu", True, BLUE)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40))
        screen.blit(menu_text, menu_rect)

        quit_text = self.font.render("Press ESC to Quit", True, RED)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 80))
        screen.blit(quit_text, quit_rect)

    def handle_click(self, pos):
        """Handle mouse clicks for UI elements"""
        if self.help_button.collidepoint(pos):
            self.show_help = not self.show_help
            if not self.show_help:
                self.help_page = 0  # Reset to first page when closing
            return True
        return False

    def handle_help_navigation(self, key):
        if self.show_help:
            if key == pygame.K_LEFT or key == pygame.K_a:
                self.help_page = max(0, self.help_page - 1)
                return True
            elif key == pygame.K_RIGHT or key == pygame.K_d:
                self.help_page = min(self.max_help_pages - 1, self.help_page + 1)
                return True
        return False

    def draw_help_button(self, screen):
        """Draw the help/info button in top right corner"""
        # Draw circular button background
        pygame.draw.circle(screen, (50, 50, 150), self.help_button.center, 20)
        pygame.draw.circle(screen, WHITE, self.help_button.center, 20, 2)

        # Draw "?" symbol
        question_font = pygame.font.Font(None, 28)
        question_text = question_font.render("?", True, WHITE)
        question_rect = question_text.get_rect(center=self.help_button.center)
        screen.blit(question_text, question_rect)

    def draw_powerup_visual(self, screen, x, y, powerup_type):
        if powerup_type == "jetpack":
            pygame.draw.rect(screen, PURPLE, (x, y, 30, 30))
            pygame.draw.rect(screen, (255, 100, 0), (x + 10, y + 30, 10, 15))
        elif powerup_type == "magnet":
            pygame.draw.circle(screen, (255, 0, 255), (x + 15, y + 15), 15)
            pygame.draw.arc(screen, RED, (x, y, 30, 30), 0, 3.14, 3)
            pygame.draw.arc(screen, BLUE, (x, y, 30, 30), 3.14, 6.28, 3)
        elif powerup_type == "multiplier":
            pygame.draw.rect(screen, GREEN, (x, y, 30, 30))
            font = pygame.font.Font(None, 20)
            text = font.render("2X", True, BLACK)
            screen.blit(text, (x + 6, y + 8))
        elif powerup_type == "coin":
            pygame.draw.circle(screen, YELLOW, (x + 15, y + 15), 12)
            pygame.draw.circle(screen, BLACK, (x + 15, y + 15), 12, 2)
            font = pygame.font.Font(None, 16)
            text = font.render("$", True, BLACK)
            screen.blit(text, (x + 11, y + 8))

    def draw_obstacle_visual(self, screen, x, y, obstacle_type):
        if obstacle_type == "train":
            pygame.draw.rect(screen, RED, (x, y, 40, 30))
            pygame.draw.rect(screen, BLACK, (x, y, 40, 30), 2)
            for i in range(2):
                for j in range(2):
                    window_x = x + 5 + j * 15
                    window_y = y + 5 + i * 10
                    pygame.draw.rect(screen, YELLOW, (window_x, window_y, 8, 8))
        elif obstacle_type == "barrier":
            pygame.draw.rect(screen, (255, 165, 0), (x, y, 40, 30))
            pygame.draw.rect(screen, BLACK, (x, y, 40, 30), 2)
            for i in range(0, 30, 6):
                pygame.draw.rect(screen, YELLOW, (x, y + i, 40, 3))

    def draw_help_dialog(self, screen):
        """Draw the help dialog overlay"""
        # Semi-transparent background
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Dialog background
        dialog_width = 800
        dialog_height = 600
        dialog_x = (SCREEN_WIDTH - dialog_width) // 2
        dialog_y = (SCREEN_HEIGHT - dialog_height) // 2
        dialog_rect = pygame.Rect(dialog_x, dialog_y, dialog_width, dialog_height)

        pygame.draw.rect(screen, (40, 40, 40), dialog_rect)
        pygame.draw.rect(screen, WHITE, dialog_rect, 3)

        # Page indicator
        page_text = self.small_font.render(f"Page {self.help_page + 1} of {self.max_help_pages}", True, WHITE)
        screen.blit(page_text, (dialog_x + 20, dialog_y + 10))

        # Navigation arrows
        if self.help_page > 0:
            prev_text = self.small_font.render("A/Left: Previous", True, GREEN)
            screen.blit(prev_text, (dialog_x + 20, dialog_y + dialog_height - 60))

        if self.help_page < self.max_help_pages - 1:
            next_text = self.small_font.render("D/Right: Next", True, GREEN)
            next_rect = next_text.get_rect()
            screen.blit(next_text, (dialog_x + dialog_width - next_rect.width - 20, dialog_y + dialog_height - 60))

        # Page content
        if self.help_page == 0:
            self.draw_controls_page(screen, dialog_x, dialog_y, dialog_width)
        elif self.help_page == 1:
            self.draw_powerups_page(screen, dialog_x, dialog_y, dialog_width)
        elif self.help_page == 2:
            self.draw_gameplay_page(screen, dialog_x, dialog_y, dialog_width)

        # Close instruction
        close_text = self.small_font.render("Click ? or press ESC to close", True, GREEN)
        close_rect = close_text.get_rect(center=(SCREEN_WIDTH // 2, dialog_y + dialog_height - 30))
        screen.blit(close_text, close_rect)

    def draw_controls_page(self, screen, dialog_x, dialog_y, dialog_width):
        title = self.font.render("CONTROLS", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, dialog_y + 50))
        screen.blit(title, title_rect)

        y_start = dialog_y + 100
        controls = [
            ("MOVEMENT:", WHITE, None),
            ("A/D or <-/->", (200, 200, 200), "Move between lanes"),
            ("W or ^", (200, 200, 200), "Jump over trains"),
            ("S or v", (200, 200, 200), "Slide under barriers"),
            ("", BLACK, None),
            ("GAME:", WHITE, None),
            ("SPACE", (200, 200, 200), "Start/Restart game"),
            ("P", (200, 200, 200), "Pause/Resume"),
            ("ESC", (200, 200, 200), "Quit game"),
        ]

        y_offset = y_start
        for key, color, description in controls:
            if key:
                if color == WHITE:
                    font = pygame.font.Font(None, 28)
                    text = font.render(key, True, color)
                    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                    screen.blit(text, text_rect)
                else:
                    key_text = self.small_font.render(key, True, color)
                    screen.blit(key_text, (dialog_x + 100, y_offset))
                    if description:
                        desc_text = self.small_font.render(description, True, color)
                        screen.blit(desc_text, (dialog_x + 250, y_offset))
            y_offset += 35

    def draw_powerups_page(self, screen, dialog_x, dialog_y, dialog_width):
        title = self.font.render("COLLECTIBLES & POWER-UPS", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, dialog_y + 50))
        screen.blit(title, title_rect)

        y_start = dialog_y + 100
        items = [
            ("coin", "COINS", "Collect for points and score", YELLOW),
            ("jetpack", "JETPACK", "Fly temporarily, avoid all obstacles", PURPLE),
            ("magnet", "MAGNET", "Attracts nearby coins automatically", (255, 0, 255)),
            ("multiplier", "2X MULTIPLIER", "Doubles points and coin value", GREEN),
        ]

        y_offset = y_start
        for visual_type, name, description, color in items:
            # Draw visual representation
            visual_x = dialog_x + 80
            visual_y = y_offset - 10
            self.draw_powerup_visual(screen, visual_x, visual_y, visual_type)

            # Draw name
            name_text = self.small_font.render(name, True, color)
            screen.blit(name_text, (visual_x + 50, y_offset))

            # Draw description
            desc_text = self.small_font.render(description, True, (200, 200, 200))
            screen.blit(desc_text, (visual_x + 50, y_offset + 20))

            y_offset += 80

    def draw_gameplay_page(self, screen, dialog_x, dialog_y, dialog_width):
        title = self.font.render("GAMEPLAY & OBSTACLES", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, dialog_y + 50))
        screen.blit(title, title_rect)

        y_start = dialog_y + 100

        # Obstacles section
        obstacles_title = pygame.font.Font(None, 28).render("OBSTACLES:", True, WHITE)
        screen.blit(obstacles_title, (dialog_x + 80, y_start))

        y_offset = y_start + 40
        obstacles = [
            ("train", "TRAINS", "Jump over these (W/^)", RED),
            ("barrier", "BARRIERS", "Slide under these (S/v)", (255, 165, 0)),
        ]

        for visual_type, name, instruction, color in obstacles:
            visual_x = dialog_x + 80
            visual_y = y_offset - 5
            self.draw_obstacle_visual(screen, visual_x, visual_y, visual_type)

            name_text = self.small_font.render(name, True, color)
            screen.blit(name_text, (visual_x + 60, y_offset))

            instruction_text = self.small_font.render(instruction, True, (200, 200, 200))
            screen.blit(instruction_text, (visual_x + 60, y_offset + 20))

            y_offset += 70

        # Speed progression
        speed_title = pygame.font.Font(None, 28).render("SPEED PROGRESSION:", True, WHITE)
        screen.blit(speed_title, (dialog_x + 80, y_offset + 20))

        speed_info = [
            "Game starts slow and speeds up over time:",
            "10s: +20% speed    30s: +50% speed",
            "1min: 2x speed     2min: 2.5x speed",
            "Goal: Survive as long as possible!"
        ]

        y_offset += 60
        for info in speed_info:
            info_text = self.small_font.render(info, True, (200, 200, 200))
            screen.blit(info_text, (dialog_x + 80, y_offset))
            y_offset += 25

