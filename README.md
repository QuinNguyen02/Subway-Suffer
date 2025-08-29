# 🚇 Subway Surfers Clone (Pygame)

An endless runner game inspired by **Subway Surfers**, built using **Python** and **Pygame**. The player controls a character that runs through train tracks, dodges obstacles, and collects coins and power-ups while aiming for a high score.

---

## 📌 Project Overview

- **Genre**: Endless Runner
- **Engine**: Pygame (Python)
- **Perspective**: 2.5D (Top-down simulated 3D movement)
- **Goal**: Survive as long as possible while collecting coins and avoiding obstacles.

---

## 🎮 Core Gameplay Features

### 1. Player Mechanics
- Left/Right movement (3 lanes)
- Jump to avoid low obstacles
- Slide to pass under high obstacles
- Speed gradually increases over time

### 2. World Generation
- Infinite scrolling environment
- Randomized obstacles: trains, barricades
- Lane-based movement system (Left, Center, Right)

### 3. Pickups
- Coins: Add to score
- Jetpack: Temporary flying mode
- Magnet: Attracts nearby coins
- 2x Multiplier: Doubles score gain for a time

### 4. UI and Score
- Score based on time survived + coins collected
- Start Menu, Pause Menu, Game Over screen

---

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download this project**
2. **Navigate to the project directory**:
   ```bash
   cd subway-suffer
   ```

3. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the game**:
   ```bash
   python main.py
   ```

---

## 🎯 Controls

| Action | Keys |
|--------|------|
| Move Left | `A` or `<-` |
| Move Right | `D` or `->` |
| Jump | `W` or `^` |
| Slide | `S` or `v` |
| Start Game | `SPACE` |
| Pause/Resume | `ESC` |
| Quit (Menu) | `Q` |
| Restart (Game Over) | `R` |
| Main Menu | `M` |

---

## 🎨 Game Elements

### Player Character
- **Blue Rectangle**: Normal running state
- **Green Rectangle**: Jumping state
- **Red Rectangle**: Sliding state

### Obstacles
- **Red Trains**: Jump over these
- **Orange Barriers**: Slide under these

### Power-ups
- **Purple Jetpack**: Fly temporarily, avoiding all obstacles
- **Magenta Magnet**: Attracts nearby coins automatically
- **Green 2X Multiplier**: Doubles score and coin collection

### Collectibles
- **Yellow Coins**: Collect for points and score

---

## 🏗️ Project Structure

```plaintext
📁 subway_surfers/
├── 📁 assets/
├── 📁 src/
│   ├── game.py          # Main game engine
│   ├── player.py        # Player character logic
│   ├── obstacle.py      # Obstacle generation and collision
│   ├── world.py         # World generation and scrolling
│   ├── powerup.py       # Power-ups and coins
│   ├── ui.py           # User interface and menus
│   └── settings.py     # Game constants and configuration
├── main.py             # Game entry point
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

---

## 🎮 Gameplay Tips

1. **Lane Strategy**: Plan your moves ahead - obstacles spawn randomly in lanes
2. **Jumping vs Sliding**: Trains require jumping, barriers require sliding
3. **Power-up Priority**: 
   - Jetpack for safety in dense obstacle areas
   - Magnet when lots of coins are visible
   - Multiplier when you're collecting many coins
4. **Speed Management**: The game gets faster over time - stay alert!
5. **Score Strategy**: Balance risk vs reward - coins give immediate points

---

## 🔧 Technical Details

### Performance
- **Target FPS**: 60 FPS
- **Resolution**: 800x600 pixels
- **Memory Usage**: Low (simple 2D graphics)

### Architecture
- **Modular Design**: Separate classes for each game component
- **Event-Driven**: Pygame event system for input handling
- **Component-Based**: Easy to extend with new features

### Customization
Edit `src/settings.py` to modify:
- Game speed and acceleration
- Spawn rates for obstacles and power-ups
- Player movement parameters
- Visual settings (colors, sizes)
- Scoring system

---

## 🚀 Future Enhancements

- [ ] Sprite-based graphics instead of colored rectangles
- [ ] Background music and sound effects
- [ ] Multiple character skins
- [ ] Daily challenges and achievements
- [ ] Online leaderboards
- [ ] Mobile touch controls
- [ ] Particle effects for power-ups
- [ ] Multiple environments (subway, city, forest)

---

## 🐛 Troubleshooting

### Common Issues

1. **"pygame not found" error**:
   ```bash
   pip install pygame
   ```

2. **Game runs too fast/slow**:
   - Check your system performance
   - Modify FPS in `settings.py`

3. **Controls not responding**:
   - Make sure the game window has focus
   - Try different key combinations (arrows vs WASD)

4. **High score not saving**:
   - Check file permissions in the game directory
   - The game creates `high_score.txt` automatically

---

## 📝 License

This project is created for educational purposes. Feel free to modify and distribute.

Enjoy playing Subway Surfers Clone! 🎮
