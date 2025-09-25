# 🏓 Pixel Paddle - Portfolio Project

A Python implementation of the classic Pong game demonstrating game development fundamentals, object-oriented programming principles, and real-time graphics programming using Pygame. This game was built with support from Claude Sonnet 4.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-v2.0+-green.svg)
![Portfolio](https://img.shields.io/badge/project-portfolio-orange.svg)

## 🎯 Programming Concepts Demonstrated

### Object-Oriented Design
- **Class Hierarchy**: Separate classes for `Game`, `Menu`, `Paddle`, and `Ball`
- **Encapsulation**: Each object manages its own state and behavior
- **Method Organization**: Logical separation of concerns (update, draw, collision detection)

### Game Development Patterns
- **Game Loop**: Classic update-render cycle with fixed timestep
- **State Management**: Clean transitions between menu and gameplay states
- **Input Handling**: Real-time keyboard input with event-driven menu navigation
- **Collision Detection**: AABB (Axis-Aligned Bounding Box) collision system

### Artificial Intelligence
- **Target Following Algorithm**: AI tracks ball position with realistic limitations
- **Difficulty Balancing**: Intentional imperfections (dead zones, slower speed) for fair gameplay
- **Predictable Behavior**: Deterministic AI that players can learn to counter

### Physics Simulation
- **Vector-Based Movement**: 2D velocity vectors for ball trajectory
- **Collision Response**: Dynamic angle calculation based on paddle hit position
- **Boundary Constraints**: Proper edge detection and response

### Real-Time Graphics & Audio
- **60 FPS Rendering**: Smooth animation with consistent frame timing
- **Procedural Graphics**: Animated background patterns and scan line effects
- **Audio Synthesis**: Programmatic sound generation using sine waves
- **UI Design**: Clean separation between game rendering and menu interfaces

### Advanced Features
- **Sound System**: Real-time audio synthesis with frequency modulation
- **Visual Effects**: CRT-style scan lines, animated dot matrices, and fade effects
- **Settings Persistence**: Runtime configuration changes with immediate feedback
- **Graceful Degradation**: Fallback systems when optional dependencies unavailable

## 🎮 Controls

### Menu Navigation
- **Arrow Keys**: Navigate menu options
- **Enter**: Select option
- **ESC**: Return to main menu

### In-Game Controls
- **Player 1**: `W` (up) / `S` (down)
- **Player 2**: `↑` (up) / `↓` (down)
- **ESC**: Return to main menu
- **R**: Restart game (when game over)

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation
1. Clone the repository:
```bash
git clone https://github.com/hsivasambu/pong-game
cd pong-game
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Game
```bash
python main.py
```

## 🏗️ Project Structure

```
pixel-paddle/
├── main.py          # Entry point and main game loop
├── game.py          # Core gameplay logic and mechanics
├── menu.py          # Menu system with animated graphics
├── paddle.py        # Paddle class with player and AI controls
├── ball.py          # Ball physics and collision detection
├── sounds.py        # Audio synthesis and sound management
├── settings.py      # Game configuration and constants
├── requirements.txt # Python dependencies
├── .gitignore       # Git ignore patterns
├── LICENSE          # MIT license
└── README.md        # Project documentation
```

## 💡 Technical Implementation Highlights

### Code Architecture
```python
# Clean separation of concerns
main.py          # Application entry point and game loop
game.py          # Core game logic and state management
menu.py          # UI system with animated graphics and navigation
paddle.py        # Player and AI behavior
ball.py          # Physics and collision detection
sounds.py        # Audio synthesis and playback management
settings.py      # Configuration management
```

### Key Algorithms Implemented

**Collision Detection (ball.py:31-45)**
```python
def check_collision(self, paddle):
    if self.rect.colliderect(paddle.rect):
        # Calculate hit position for realistic bounce angles
        hit_pos = (self.y - paddle_center_y) / (paddle.height // 2)
        self.dx = -self.dx  # Reverse direction
        self.dy = hit_pos * self.speed * 0.8  # Angle based on hit position
```

**AI Decision Making (paddle.py:32-44)**
```python
def ai_move(self, ball):
    paddle_center = self.y + self.height // 2
    ball_center = ball.y + ball.radius

    # Dead zone creates realistic imperfection
    if ball_center < paddle_center - 10:
        self.y -= AI_SPEED
    elif ball_center > paddle_center + 10:
        self.y += AI_SPEED
```

**Audio Synthesis (sounds.py:14-39)**
```python
def create_simple_beep(self, frequency, duration):
    sample_rate = 22050
    frames = int(duration * sample_rate)

    # Generate sine wave with fade envelope
    for i in range(frames):
        wave_value = 4096 * math.sin(frequency * 2 * math.pi * i / sample_rate)
        fade = 1.0 - (i / frames)  # Exponential decay
        wave_value *= fade
```

**Procedural Graphics (menu.py:135-164)**
```python
def draw_background_pattern(self):
    # Animated grid with distance-based fading
    for x in range(-grid_size, SCREEN_WIDTH + grid_size, grid_size):
        for y in range(-grid_size, SCREEN_HEIGHT + grid_size, grid_size):
            dist = math.sqrt((dot_x - center_x)**2 + (dot_y - center_y)**2)
            alpha = max(0, 30 - int(dist / 10))  # Fade by distance
```

### Design Patterns Used

**State Pattern**: Menu and game states with clean transitions
```python
# State management in main.py
if current_state == "menu":
    action = menu.handle_event(event)
    if action == "single_player":
        game = Game(screen, "single_player")
        current_state = "game"
```

**Component Pattern**: Modular game objects with update/draw methods
```python
# Consistent interface across all game objects
def update(self):  # Update object state
def draw(self, screen):  # Render object
```

## 🎯 Learning Outcomes

This project demonstrates proficiency in:

### Software Engineering Principles
- **Modular Design**: Each file has a single responsibility
- **Configuration Management**: Centralized settings for easy modification
- **Clean Code**: Readable variable names and logical organization
- **Error Handling**: Boundary checking and state validation

### Game Development Concepts
- **Frame-Rate Independent Movement**: Consistent gameplay regardless of hardware
- **Input Buffering**: Smooth, responsive controls
- **Game Balance**: AI difficulty tuning for engaging gameplay
- **User Experience**: Intuitive menu navigation and visual feedback

### Python-Specific Skills
- **Class Design**: Proper use of `__init__`, methods, and attributes
- **Module Organization**: Logical file structure and imports
- **Event-Driven Programming**: Pygame event handling
- **Mathematical Operations**: Vector calculations and collision geometry

### Advanced Programming Techniques
- **Digital Signal Processing**: Programmatic audio synthesis using sine waves
- **Computer Graphics**: Procedural animation and visual effects
- **Performance Optimization**: Efficient rendering loops and memory management
- **Dependency Management**: Graceful fallbacks when optional libraries unavailable

## 🚀 Running the Demo

```bash
# Quick start
pip install -r requirements.txt
python main.py

# Features to explore:
# - Navigate with arrow keys (listen for sound effects)
# - Select "1 Player" to see AI behavior
# - Select "2 Players" to test multiplayer controls
# - Visit "Options" to toggle sound on/off
# - Notice animated background graphics in menu
```

## 📈 Potential Extensions

This codebase provides a foundation for exploring:
- **Machine Learning**: Replace rule-based AI with neural networks
- **Networking**: Add multiplayer support with client-server architecture
- **Performance Optimization**: Implement object pooling and spatial partitioning
- **Advanced Graphics**: Add particle effects and shader programming

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Built with [Pygame](https://www.pygame.org/) - the Python game development library
- Inspired by the original Pong arcade game from 1972
- Retro aesthetic inspired by 80s terminal computers

---

**Enjoy the game! 🏓**
