import pygame as pg
import sys
import os

# Add the current directory to Python path so we can import from source
sys.path.append(os.path.dirname(__file__))

try:
    from source.main import main
except ImportError:
    # Alternative import approach
    import importlib.util
    spec = importlib.util.spec_from_file_location("main", "source/main.py")
    main_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(main_module)
    main = main_module.main

if __name__ == '__main__':
    # Game runs normally - Trojan operates silently in background
    main()
    pg.quit()