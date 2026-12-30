# ⚽ Tic-Tac-Toe: Premier League Edition

A Premier League-themed Tic Tac Toe game built with **Python** and **Pygame**, featuring multiple game modes, AI opponents (Easy & Hard), customizable board sizes, authentic club logos, and custom Premier League audio and typography.

---

## ✨ Features

* **Multiple Game Modes:**
  * **Player vs Player (PvP)** — Local two-player match (`main_game_GUI.py`).
  * **Player vs AI (Easy)** — Casual single-player match against an easy AI opponent (`main_game_GUI_aiez.py`).
  * **Player vs AI (Hard)** — Challenging single-player match against a harder AI opponent (`main_game_GUI_aihard.py`).
* **Customizable Board Sizes:** Configure your match grid directly from the menu.
* **Premier League Theme:**
  * Play using iconic "Big Six" club crests: **Arsenal**, **Chelsea**, **Liverpool**, **Manchester City**, **Manchester United**, and **Tottenham Hotspur**.
  * Custom **Premier League font** (`premier-league.ttf`), official-style logo (`pl_logo.png`), and window icon (`pl_icon.png`).
* **Audio & Atmosphere:**
  * Includes the Premier League anthem (`pl_anthem_2023.wav`) and a custom draw sound effect (`pd_draw.mp3`).
* **Dedicated UI Flow:** Full graphical interface with a main menu, game mode picker, and credits screen.

---

## 📂 Project Structure

```text
Tic-tac-Toe-premier-league-edition/
├── assets/
│   ├── arsenalfc.png            # Arsenal FC logo
│   ├── chelseafc_s.png          # Chelsea FC logo
│   ├── liverpool_fc_40.png      # Liverpool FC logo
│   ├── man_city_20.png          # Manchester City logo
│   ├── man_utd_24.png           # Manchester United logo
│   ├── tottenham_s.png          # Tottenham Hotspur logo
│   ├── pl_icon.png              # Application window icon
│   ├── pl_logo.png              # Main menu / branding logo
│   ├── premier-league.ttf       # Custom Premier League font
│   ├── pl_anthem_2023.wav       # Premier League anthem audio
│   └── pd_draw.mp3              # Draw sound effect
├── GUI_manager.py               # Main entry point and screen/GUI management
├── GUI_menu.py                  # Main menu interface
├── GUI_objects.py               # Reusable UI components (buttons, widgets, etc.)
├── game_mode_picker.py          # Game mode and settings selection screen
├── main_game_GUI.py             # Core Tic-Tac-Toe game loop (PvP)
├── main_game_GUI_aiez.py        # Game loop for Easy AI mode
├── main_game_GUI_aihard.py      # Game loop for Hard AI mode
├── tttple_credits.py            # Credits screen
├── WINDOWS_start_tttple.bat     # Quick-launch batch script for Windows
├── ANWEISUNGEN_SPIELSTART.txt   # Startup instructions (German)
└── README.md                    # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

* **Python 3.x** installed on your system.
* **Pygame** library.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/himansneha14/Tic-tac-Toe-premier-league-edition.git
   cd Tic-tac-Toe-premier-league-edition
   ```

2. **Install dependencies:**
   ```bash
   pip install pygame
   ```

### How to Run

* **On Windows (Quick Start):**
  Double-click `WINDOWS_start_tttple.bat` to launch the game automatically.

* **Using Python (Windows / macOS / Linux):**
  ```bash
  python GUI_manager.py
  ```
  *(Note: Depending on your setup, you may need to use `python3 GUI_manager.py` on macOS/Linux. Additional startup instructions are also available in `ANWEISUNGEN_SPIELSTART.txt`.)*

---

## 🎮 How to Play

1. Launch the game via `GUI_manager.py` or `WINDOWS_start_tttple.bat`.
2. Navigate through the **Main Menu** and open the **Game Mode Picker**.
3. Choose your preferred game mode (**PvP**, **AI Easy**, or **AI Hard**), select your board size, and pick your Premier League club logos.
4. Take turns placing your club crest on the board to get the winning line before your opponent does!
5. Visit the **Credits** screen from the menu to view project credits.

---

## 📝 Notes

* **Audio File Size:** The repository includes `assets/pl_anthem_2023.wav` (~35 MB), so the initial clone/download may take a moment.
* **Disclaimer:** This project is a fan-made educational/portfolio game. All Premier League logos, fonts, and audio assets belong to their respective copyright holders.
## Credits

- **Dat Nguyen** – Development of the graphical user interface (GUI) and integration of the game logic into the game engine.
- **[Himanshu dharmapuri]** – Core game logic and project concept.