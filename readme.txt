
KNIGHT RUNNER - Game Documentation

GAME DESCRIPTION:

Knight Runner is a side-scrolling runner game where you control a knight 
who must survive for 60 seconds while collecting gold coins and avoiding 
enemies. The game features sprite animations, background music, and 
sound effects.

===========================================

LIBRARIES USED:

- pgzero (Pygame Zero) - Game framework
- random - For random enemy and coin positioning
- time - For timer and win condition

===========================================

HOW TO INSTALL AND RUN:


1. Install Python 3.12 or higher

2. Install Pygame Zero:
   pip install pgzero

3. Make sure your folder structure looks like this:
   
   Knight runner/
   ├── game.py
   ├── hero.py
   ├── readme.txt
   ├── images/
   │   ├── run__000.png to run__007.png
   │   ├── bat.png
   │   ├── bat_fly.png
   │   ├── spikes.png
   │   ├── coingold.png
   │   ├── house2.png
   │   └── moon.png
   ├── sounds/
   │   ├── collect.wav
   │   └── lose.wav
   └── music/
       └── gamemusic.mp3
        

4. Run the game:
   python game.py

===========================================

GAME CONTROLS:

- SPACE BAR: Make the knight jump
- ESC KEY: Pause the game
- MOUSE: Click buttons in menus

===========================================

GAME FEATURES:


Main Menu:
   - START button - Begin the game
   - SOUND ON/OFF button - Toggle all audio
   - QUIT button - Exit the game

Gameplay:
   - Survive for 60 seconds to win
   - Jump over bats and spikes
   - Collect gold coins (15 points each)
   - Timer shows remaining time
   - Score displayed in top-left corner

Pause Menu (press ESC during gameplay):
   - RESUME - Continue playing
   - SOUND ON/OFF - Toggle audio
   - QUIT - Exit to desktop

Win Screen (survive 60 seconds):
   - Shows final score
   - PLAY AGAIN - Restart the game
   - QUIT - Exit the game

Game Over Screen (hit an enemy):
   - Shows final score
   - PLAY AGAIN - Restart the game

===========================================

FILE DESCRIPTIONS:
----------------

game.py - Main game file containing:
   - Game initialization
   - Button class
   - Game logic (update, draw)
   - Menu systems
   - Collision detection

hero.py - Custom class for sprite animations:
   - Handles frame-based animation
   - Manages actor position and movement
   - Provides collision detection

images/ - Contains all sprite images
sounds/ - Contains sound effect files
music/ - Contains background music files

===========================================

CUSTOM CLASSES:
--------------------------------

1. Button Class (in game.py):
   - Creates clickable UI buttons
   - Handles hover effects
   - Manages click callbacks

2. Hero Class (in hero.py):
   - Manages sprite animations
   - Controls character movement
   - Handles collision detection

===========================================

TROUBLESHOOTING:

If images don't appear:
   - Check that all image files are in the 'images' folder
   - Verify image names match the code exactly

If no sound:
   - Check that sound files are in 'sounds' and 'music' folders
   - Ensure sound_on is set to True
   - Click the SOUND button to toggle audio

If game doesn't start:
   - Make sure Pygame Zero is installed: pip install pgzero
   - Run with: python game.py


