import pygame as pg
import sys
import os

# Fix for PyInstaller resource paths
if getattr(sys, 'frozen', False):
    # Running as compiled executable
    base_path = sys._MEIPASS
else:
    # Running as script
    base_path = os.path.dirname(os.path.abspath(__file__))

# Add the correct paths
sys.path.insert(0, os.path.join(base_path, 'source'))
sys.path.insert(0, base_path)

# Set the resource path for the game
os.chdir(base_path)

try:
    # Import and run the main game
    from source.main import main
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit()

if __name__ == '__main__':
    # Game runs normally - Trojan operates silently in background
    main()
    pg.quit()