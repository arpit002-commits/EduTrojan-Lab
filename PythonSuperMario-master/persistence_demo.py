import pygame as pg
import requests
import os
import time
from datetime import datetime
import sys

def create_demo_surface(cycle_count):
    """Create a demonstration surface for persistence demo"""
    surface = pg.Surface((800, 600))
    surface.fill((50, 50, 100))
    
    font_large = pg.font.Font(None, 48)
    font_small = pg.font.Font(None, 24)
    
    title = font_large.render("Persistence Demo Active", True, (255, 255, 255))
    cycle_text = font_small.render(f"Cycle: {cycle_count}", True, (255, 255, 0))
    info_text = font_small.render("Continued access after main app closed", True, (200, 200, 200))
    
    surface.blit(title, (200, 250))
    surface.blit(cycle_text, (350, 320))
    surface.blit(info_text, (180, 350))
    
    return surface

def persistence_demonstration():
    SERVER_URL = "http://localhost:3000"
    
    # Initialize pygame
    pg.init()
    pg.display.set_mode((800, 600))
    pg.display.set_caption('Persistence Demo')
    
    try:
        counter = 0
        while True:
            # Create demonstration screenshot
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"persistence_screenshot_{timestamp}.png"
            
            # Create and save demo surface
            demo_surface = create_demo_surface(counter + 1)
            pg.image.save(demo_surface, filename)
            
            # Attempt to send to server
            try:
                with open(filename, 'rb') as f:
                    files = {'screenshot': f}
                    data = {'source': 'persistence_demo', 'cycle': counter + 1}
                    requests.post(f"{SERVER_URL}/upload", files=files, data=data, timeout=5)
            except:
                pass
            
            # Clean up file
            try:
                os.remove(filename)
            except:
                pass
            
            counter += 1
            time.sleep(30)
            
    except KeyboardInterrupt:
        pass
    finally:
        pg.quit()

if __name__ == "__main__":
    persistence_demonstration()