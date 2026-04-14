# Platformer Game

A base platformer game built with **Pygame**, featuring a modular structure ready for expansion.

## 🎮 Controls

| Key | Action |
|-----|--------|
| ← → | Move left/right |
| Space | Jump |
| ESC | Pause/Unpause |

## 📁 Project Structure

```
xd/
├── main.py              # Entry point
├── src/
│   ├── engine.py        # Main game engine & loop
│   ├── entities/
│   │   ├── player.py    # Player character class
│   │   └── platform.py  # Platform class
│   ├── levels/          # Level definitions (WIP)
│   └── utils/           # Utility functions (WIP)
├── config/
│   └── settings.py      # Game configuration
├── assets/
│   ├── images/          # Sprite images
│   ├── sounds/          # Sound effects & music
│   └── fonts/           # Custom fonts
├── .gitignore
├── README.md
└── TODO.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone or navigate to the project directory:
   ```bash
   cd xd
   ```

2. Install dependencies:
   ```bash
   pip install pygame
   ```

3. Run the game:
   ```bash
   python main.py
   ```

## 🛠️ Development

### Configuration

All game settings (screen size, colors, player physics, etc.) are in `config/settings.py`.

### Adding New Features

- **New entities**: Add to `src/entities/`
- **New levels**: Add to `src/levels/`
- **Utility functions**: Add to `src/utils/`
- **Assets**: Place in the appropriate `assets/` subfolder

## 📝 License

This project is open source and available for personal and educational use.
