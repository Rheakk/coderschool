# ============================================================
# PROJECT 1: DODGE & SCORE
# Concepts: variables, data types, conditionals, loops, functions
# Controls: LEFT / RIGHT arrow keys to move, dodge the falling enemies
# Run: python game.py
# ============================================================

import pygame
import random
import sys

# ── Constants ────────────────────────────────────────────────
WIDTH, HEIGHT = 600, 700
FPS = 60

# Colors (R, G, B)
BLACK      = (0,   0,   0)
WHITE      = (255, 255, 255)
BG_COLOR   = (15,  15,  40)   # dark navy
PLAYER_COL = (80,  200, 255)  # cyan
ENEMY_COL  = (255,  80,  80)  # red
SCORE_COL  = (255, 220,  60)  # gold
LIVES_COL  = (255, 120, 180)  # pink
TRAIL_COL  = (40,  100, 180)  # dim blue
LEVEL_COL  = (120, 255, 160)  # green


# ── Helper functions ──────────────────────────────────────────

def draw_text(surface, text, size, x, y, color=WHITE, anchor="topleft"):
    """Draw text on a surface at (x, y). anchor can be topleft or center.

    Steps:
      1. Create a font object using pygame.font.SysFont (monospace, bold)
      2. Render the text string into a Surface (label)
      3. Get the label's rect and set its position using setattr + anchor
      4. Blit (draw) the label onto the surface
    """
    # TODO: Create the font object
    font = None

    # TODO: Render the text into an image (label)
    label = None

    # TODO: Get the bounding rect of the label
    rect = None

    # TODO: Position the rect using setattr(rect, anchor, (x, y))

    # TODO: Draw the label onto the surface
    pass


def draw_player(surface, x, y, size=30):
    """Draw the player as a little spaceship triangle.

    Steps:
      1. Define a list of 4 points (nose, bottom-left, center indent, bottom-right)
         using the x, y, and size values
      2. Draw a filled polygon using PLAYER_COL
      3. Draw an engine glow: a small filled circle below the ship in orange
    """
    # TODO: Define the 4 corner points of the ship polygon
    points = []

    # TODO: Draw the ship polygon
    pass

    # TODO: Draw the engine glow circle (hint: use (255, 180, 60) as the color)
    pass


def draw_enemy(surface, x, y, size=18):
    """Draw an enemy as a spiky diamond shape.

    Steps:
      1. Define 4 points forming a diamond (top, right, bottom, left)
      2. Draw a filled polygon in ENEMY_COL
      3. Draw an outline polygon (width=2) in a lighter red (255, 160, 160)
    """
    # TODO: Define the 4 diamond points
    points = []

    # TODO: Draw the filled diamond
    pass

    # TODO: Draw the outline
    pass


def check_collision(px, py, ex, ey, radius=36):
    """Return True if the player and an enemy are overlapping.

    Steps:
      1. Calculate the difference in x (dx) and y (dy) between the two positions
      2. Use the Pythagorean theorem to find the straight-line distance
         distance = sqrt(dx*dx + dy*dy)  →  hint: use ** 0.5
      3. Return True if distance < radius, otherwise False
    """
    # TODO: Calculate dx and dy
    dx = 0
    dy = 0

    # TODO: Calculate the distance using the Pythagorean theorem
    distance = 0

    # TODO: Return whether the distance is within the collision radius
    pass


def spawn_enemy(level):
    """Return a new enemy dict with a random x position and level-based speed.

    An enemy is a dictionary: {"x": ..., "y": ..., "speed": ...}

    Steps:
      1. Pick a random x between 30 and WIDTH-30
      2. Calculate speed: start at 2.5, add (level-1)*0.6, add random noise (-0.3 to +0.6)
      3. Set y to -20 (just above the screen)
      4. Return the dict
    """
    # TODO: Choose a random x position
    x = 0

    # TODO: Calculate the enemy's speed based on the current level
    speed = 0

    # TODO: Return the enemy as a dictionary
    pass


# ── Screen: START ─────────────────────────────────────────────

def show_start_screen(screen, clock):
    """Display the start screen and wait for the player to press SPACE.

    Steps:
      1. Loop until the player presses SPACE
      2. Each frame: fill the screen, draw the title and instructions, flip the display
      3. Handle the QUIT event (pygame.quit + sys.exit)
      4. When SPACE is pressed, break out of the loop
    """
    waiting = True
    while waiting:
        # TODO: Tick the clock at FPS
        pass

        # TODO: Fill the screen with BG_COLOR
        pass

        # TODO: Draw the title "DODGE & SCORE" near the top center
        pass

        # TODO: Draw instruction lines (controls, lives, etc.)
        pass

        # TODO: Draw "Press SPACE to start"
        pass

        # TODO: Flip the display
        pass

        # TODO: Handle events — quit on QUIT, set waiting=False on SPACE
        for event in pygame.event.get():
            pass


# ── Screen: GAME OVER ─────────────────────────────────────────

def show_game_over(screen, clock, score):
    """Display the game-over screen. Return True to restart, or quit on Q.

    Steps:
      1. Loop until the player presses R (restart) or Q (quit)
      2. Each frame: fill screen, draw "GAME OVER", show final score, flip display
      3. On R → return True; on Q → pygame.quit() and sys.exit()
    """
    waiting = True
    while waiting:
        # TODO: Tick the clock
        pass

        # TODO: Fill the screen with BG_COLOR
        pass

        # TODO: Draw "GAME OVER" in large text (ENEMY_COL)
        pass

        # TODO: Draw the final score
        pass

        # TODO: Draw "Press R to play again" and "Press Q to quit"
        pass

        # TODO: Flip the display
        pass

        # TODO: Handle events
        for event in pygame.event.get():
            pass
            # On QUIT → pygame.quit() + sys.exit()
            # On R key → return True
            # On Q key → pygame.quit() + sys.exit()

    return False


# ── Main game loop ────────────────────────────────────────────

def run_game():
    """Initialise pygame, show start screen, then run the main game loop."""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge & Score")
    clock = pygame.time.Clock()

    show_start_screen(screen, clock)

    # ── Game state variables ──────────────────────────────────
    # TODO: Set starting player_x to the horizontal center of the screen
    player_x = 0

    # TODO: Set player_y near the bottom (e.g. HEIGHT - 80)
    player_y = 0

    player_speed = 6
    player_size  = 30

    score = 0
    lives = 3
    level = 1
    frame = 0           # counts every loop tick
    spawn_interval = 55 # frames between enemy spawns (shrinks as level grows)

    enemies = []        # list of enemy dicts
    trail   = []        # list of (x, y) positions for the motion trail

    running = True

    while running:
        # TODO: Tick the clock to cap at FPS
        pass

        frame += 1

        # ── Events ───────────────────────────────────────────
        for event in pygame.event.get():
            # TODO: On QUIT → pygame.quit() + sys.exit()
            # TODO: On ESCAPE key → set running = False
            pass

        # ── Player movement ───────────────────────────────────
        keys = pygame.key.get_pressed()

        # TODO: If LEFT arrow is pressed, decrease player_x by player_speed
        pass

        # TODO: If RIGHT arrow is pressed, increase player_x by player_speed
        pass

        # TODO: Clamp player_x so the ship can't leave the screen
        #       Left boundary:  player_x should not go below player_size
        #       Right boundary: player_x should not exceed WIDTH - player_size
        pass

        # ── Motion trail ─────────────────────────────────────
        # TODO: Append the current (player_x, player_y) to the trail list
        pass

        # TODO: If the trail has more than 10 entries, remove the oldest one (index 0)
        pass

        # ── Level progression ─────────────────────────────────
        # TODO: Update level: level = 1 + score // 10
        pass

        # TODO: Update spawn_interval: decreases with level, minimum of 20
        #       Formula: max(20, 55 - (level - 1) * 5)
        pass

        # ── Spawn enemies ─────────────────────────────────────
        # TODO: If frame is divisible by spawn_interval, append a new enemy
        #       Use: enemies.append(spawn_enemy(level))
        pass

        # ── Update enemies ────────────────────────────────────
        alive_enemies = []
        for enemy in enemies:
            # TODO: Move the enemy downward by its speed
            pass

            # TODO: Check collision with the player using check_collision()
            #       If colliding:
            #         - subtract 1 from lives
            #         - if lives <= 0, set running = False
            #         - use 'continue' to skip adding this enemy to alive_enemies
            pass

            # TODO: If the enemy is still on screen (y < HEIGHT + 30), keep it
            #       Otherwise it has been dodged successfully → add 1 to score
            pass

        enemies = alive_enemies

        # ── Draw ─────────────────────────────────────────────
        # TODO: Fill the background with BG_COLOR
        pass

        # TODO: Draw the starfield — 60 static dots across the screen
        #       For each i in range(60):
        #         sx = (i * 137 + 41) % WIDTH
        #         sy = (i * 97  + 13) % HEIGHT
        #         brightness = 80 + (i * 53) % 120
        #         draw a 1-pixel circle at (sx, sy) in (brightness, brightness, brightness)
        pass

        # TODO: Draw the motion trail
        #       For each (tx, ty) in trail, draw a small circle.
        #       Make earlier positions more transparent by scaling with (i / len(trail))
        pass

        # TODO: Draw each enemy using draw_enemy()
        pass

        # TODO: Draw the player using draw_player()
        pass

        # ── HUD ───────────────────────────────────────────────
        # TODO: Draw score (top-left), lives (below score), level (top-right)
        pass

        # TODO: Draw a level-up flash message in the center of the screen
        #       Show it for the first 8 frames of every second: frame % FPS < 8
        #       Only show when level > 1
        pass

        # TODO: Flip the display to show the new frame
        pass

    # ── Game Over ─────────────────────────────────────────────
    return show_game_over(screen, clock, score)


# ── Entry point ───────────────────────────────────────────────
if __name__ == "__main__":
    while True:
        restart = run_game()
        if not restart:
            break
