#!/usr/bin/env python3
"""
Subway Surfers Clone - Main Entry Point
An endless runner game inspired by Subway Surfers, built with Pygame.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    import pygame
    from game import Game
except ImportError as e:
    print("Error: Missing required dependencies!")
    print("Please install pygame by running: pip install -r requirements.txt")
    print(f"Import error: {e}")
    sys.exit(1)

def main():
    """Main function to start the game"""
    print("Starting Subway Surfers Clone...")
    print("Controls:")
    print("  A/D or Arrow Keys: Move Left/Right")
    print("  W/Up Arrow: Jump")
    print("  S/Down Arrow: Slide")
    print("  ESC: Pause/Resume")
    print("  Space: Start Game")
    print("  Q: Quit from Menu")
    print()

    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error running game: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
